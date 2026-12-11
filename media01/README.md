# media01

Deze VM draait Authentik, Jellyfin, de beheerapp en de uitnodigingspagina. Traefik op edge01 verwijst naar de webbackends op deze VM.

| Bestand | Functie |
|---|---|
| [compose.yml](compose.yml) en [join-page/](join-page/) | Statische uitnodigingspagina |
| [authentik/compose.yml](authentik/compose.yml) | Authentik-server, worker en PostgreSQL |
| [authentik/.env.example](authentik/.env.example) | Velden voor de lokale Authentik-instellingen |
| [jellyfin/compose.yml](jellyfin/compose.yml) | Jellyfin met een read-only mediamount en de hostkoppeling naar Authentik |
| [adminapp/](adminapp/) | Beheerapp achter Traefik en Authentik forward auth |

De groepsrechten staan in de [identiteitsmatrix](../docs/access/identity-access-matrix.md). De [acceptatietests](../docs/testing/acceptance-tests.md) bevatten het bewijs voor OIDC, Direct Play, TOTP en de uitnodigingspagina.
