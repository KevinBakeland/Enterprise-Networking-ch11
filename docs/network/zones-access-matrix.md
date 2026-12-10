# Toegangsregelmatrix

| Bron | Doel | Protocol | Actie en reden | Handhaving | Test |
|---|---|---|---|---|---|
| Guest | Interne diensten | TCP/8096 | Weigeren, interne backend | Zonefilter, te verifiëren | SEC-01 |
| Guest | Beheer | TCP/22 | Weigeren, beheer beperken | Zonefilter, te verifiëren | SEC-01 |
| IT | Drie VM’s | TCP/22 | Toestaan, beheer met sleutel | SSH en netwerktoegang | MGT-01 |
| Tailnetlid | edge01 | TCP/80,443 | Toestaan, webproxy | Tailscale-policy | VPN-04 |
| Tailnetlid | edge01 | TCP/53, UDP/53 | Toestaan, Split DNS | Tailscale-policy | DNS-01 |
| Minecraft-groep | game01 | TCP/25565 | Toestaan, spelverkeer | Tailscale-policy en whitelist | VPN-02, MC-01 |
| Tailnetlid buiten Minecraft-groep | game01 | TCP/25565 | Weigeren, beperkte speltoegang | Tailscale-policy | VPN-03 |
| Externe spelers | game01 | TCP/25575 | Weigeren, RCON uit | Minecraft-instelling en netwerk | MC-02 |
| edge01 | media01 | TCP/8081 | Toestaan, uitnodigingspagina | Docker-firewall op media01 | WEB-02 |
| Eindgebruiker | media01 | TCP/8081 | Weigeren, proxy verplicht | Docker-firewall op media01 | PRX-03 |
| edge01 | media01 | TCP/8096 | Toestaan, Jellyfin-proxy | Backendfilter | PRX-02 |
| Eindgebruiker | media01 | TCP/8096 | Weigeren, proxy verplicht | Backendfilter | PRX-02 |
| edge01 | game01 | TCP/8083 | Toestaan, kaartproxy | Docker DOCKER-USER | MAP-01 |
| Eindgebruiker | game01 | TCP/8083 | Weigeren, kaartproxy verplicht | Docker DOCKER-USER | MAP-03 |
| Playtester | Adminroute | HTTP | Weigeren, IT-groep vereist | Traefik en Authentik | SEC-02 |
| Eindgebruiker | PostgreSQL en Traefik-dashboard | TCP/5432 en TCP/8080 | Weigeren, interne diensten | Interne grenzen en publicatie | PRX-03 |
