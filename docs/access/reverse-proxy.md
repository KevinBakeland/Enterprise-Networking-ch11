# Reverse proxy

| Route | Bestemming en controle |
|---|---|
| join.pixelpeak.test | media01:8081, zonder login |
| jellyfin.pixelpeak.test | media01:8096, Jellyfin SSO via Authentik OIDC |
| auth.pixelpeak.test | Authentik op media01 |
| admin.pixelpeak.test | media01:8082, Authentik forward auth |
| map.pixelpeak.test | game01:8083, Authentik forward auth |

Kaart en admin gebruiken afzonderlijke forward-auth-middlewares. Hun outpostroutes zijn beperkt tot het outpostpad. De actieve Traefik-configuratie moet nog als geredigeerde export worden toegevoegd.
