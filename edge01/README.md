# edge01

Deze VM is de ingang voor de webdiensten. Traefik luistert op het labadres en op het Tailscale-adres. Dnsmasq levert de PixelPeak-records aan tailnetgebruikers.

| Bestand | Functie |
|---|---|
| [compose.yml](compose.yml) | Traefik, luisteradressen en accesslogging |
| [traefik/dynamic/](traefik/dynamic/) | Hostroutes naar Authentik, Jellyfin, de uitnodiging, de kaart en de beheerapp |
| [dns/dnsmasq.conf](dns/dnsmasq.conf) | Split DNS voor de webdiensten en Minecraft |
| [statuspagina/](statuspagina/) | Beschikbaarheidscontrole voor uitnodiging, Jellyfin en kaartaanmelding |

Zie het [installatieoverzicht](../docs/operations/installation-runbook.md) en de controles DNS-01, PRX-01 en STATUS-01 in het [testverslag](../docs/testing/acceptance-tests.md).
