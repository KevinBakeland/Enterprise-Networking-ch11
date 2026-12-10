# Architectuur

```mermaid
flowchart LR
  Client -->|HTTP via LAN of Tailscale| Edge[edge01 · Traefik en DNS]
  Edge -->|Jellyfin 8096, uitnodiging 8081, admin 8082| Media[media01]
  Edge -->|Forward auth| Auth[Authentik op media01]
  Edge -->|BlueMap 8083| Game[game01]
  Client -->|Minecraft TCP 25565 via Tailscale| Game
  Media -->|Jellyfin OIDC| Auth
```

De uitnodigingspagina biedt openbare uitleg binnen de afgesproken bereikbaarheid van het lab. Jellyfin controleert de identiteit via OIDC. De kaart en beheerpagina gebruiken forward auth. Minecraft combineert netwerktoegang via Tailscale met een whitelist in de server. Deze lagen begrenzen onafhankelijk welke dienst en welke gebruiker toegang krijgen.

BlueMap draait in dezelfde container als Paper. Docker stuurt hostpoort 8083 door naar BlueMap op containerpoort 8100. De statuspagina draait op edge01 en controleert drie routes via Traefik.
