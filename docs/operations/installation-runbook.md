# Installatie en controles

Dit runbook beschrijft de installatievolgorde. De configuratie-export per VM is nog nodig om het lab vanaf een lege VM te reproduceren.

1. Maak de drie Debian-VM’s volgens het VM- en IP-plan. Verifieer SSH met sleutel.
2. Configureer Tailscale en Split DNS. Verifieer DNS-01 en de beperkte speltoegang.
3. Start de Compose-projecten op edge01 en media01. Controleer de vijf Traefik-routes en het backendfilter.
4. Configureer Authentik-groepen, outpost, OIDC en TOTP. Voer de positieve en negatieve toegangstests uit.
5. Start Minecraft op game01. De bestaande wereld is geback-upt vóór de overstap naar Paper 1.21.8 en BlueMap 5.13. Controleer whitelist, RCON en de kaart via de proxy.
6. Start de statuspagina op edge01 in `~/pixelpeak/edge01/statuspagina` met `sudo docker compose up -d`. Open op het labnetwerk `http://10.20.27.161:8090/`. Bij een hercontrole vraagt de pagina de uitnodigingsroute, Jellyfin /health en de kaartredirect op. STATUS-01 beschrijft de uitvaltest. De pagina toont alleen de status en het controletijdstip. Bereikbaarheid buiten het afgesproken labnetwerk is nog te verifiëren.
