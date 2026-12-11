from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from zoneinfo import ZoneInfo

EDGE_IP = "10.20.27.161"
CHECKS = [
    ("Uitnodigingspagina", "join.pixelpeak.test", "/"),
    ("Jellyfin", "jellyfin.pixelpeak.test", "/health"),
    ("Wereldkaart", "map.pixelpeak.test", "/"),
]


def check(service):
    name, host, path = service
    connection = HTTPConnection(EDGE_IP, timeout=3)
    try:
        connection.request("GET", path, headers={"Host": host})
        response = connection.getresponse()
        if name == "Jellyfin":
            return response.status == 200 and response.read(128).strip() == b"Healthy"
        if name == "Wereldkaart":
            return response.status == 302 and bool(response.getheader("Location"))
        return response.status == 200
    except (OSError, HTTPException):
        return False
    finally:
        connection.close()


class StatusPage(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        with ThreadPoolExecutor(max_workers=3) as executor:
            results = list(executor.map(check, CHECKS))

        rows = []
        for (name, _, _), available in zip(CHECKS, results):
            status = "Beschikbaar" if available else "Onbereikbaar"
            color = "up" if available else "down"
            rows.append(f'<li>{name}<strong class="{color}">{status}</strong></li>')

        now = datetime.now(ZoneInfo("Europe/Brussels"))
        body = f"""<!doctype html>
<html lang="nl">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PixelPeak-status</title>
<style>
  body {{ background: #101923; color: #eef4fa; font: 1rem system-ui; }}
  main {{ max-width: 34rem; margin: 8vh auto; padding: 1rem; }}
  ul {{ padding: 0 1rem; background: #1a2837; border-radius: .75rem; }}
  li {{ display: flex; justify-content: space-between; gap: .75rem;
        padding: 1rem 0; border-bottom: 1px solid #405168; }}
  li:last-child {{ border-bottom: 0; }}
  .up {{ color: #98e3b4; }}
  .down {{ color: #ffaba9; }}
  a {{ color: #acdbff; }}
</style>
<main>
  <h1>PixelPeak-status</h1>
  <ul>{''.join(rows)}</ul>
  <p>Laatste controle <time datetime="{now.isoformat()}">{now:%d/%m/%Y om %H:%M:%S}</time></p>
  <p><a href="/">Opnieuw controleren</a></p>
</main>
</html>""".encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


ThreadingHTTPServer((EDGE_IP, 8090), StatusPage).serve_forever()
