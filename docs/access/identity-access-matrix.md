# Identity-accessmatrix

| Rol of groep | Toegang |
|---|---|
| Zonder sessie | Uitnodigingspagina |
| pp-pending-players | Wachtstatus zonder servicerechten |
| pp-playtesters | Kandidatenrol voor Minecraft. Effectieve toegang vereist de Tailscale-groep en whitelist |
| pp-media-users | Jellyfin via OIDC |
| pp-map-viewers | Wereldkaart via forward auth |
| pp-it-admins | Beheerapp met TOTP |

Zie IAM-01, IAM-05, JEL-01, JEL-02, MAP-01 en MAP-02. De praktijktesten voor aangeleverde aanmeldheaders zijn open.
