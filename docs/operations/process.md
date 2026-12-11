# Procesdossier

1. Eerst zijn de drie VM’s en de labadressen gecontroleerd. PVE-01 en MGT-01 leggen resources en SSH vast.
2. Daarna zijn Tailscale, Split DNS en directe Minecraft-toegang geverifieerd. Het tweede account moest voor de toegangsproeven op het PixelPeak-tailnet aangesloten zijn.
3. Traefik is gebruikt als ingang voor de webdiensten. Rechtstreekse backendpoorten zijn afzonderlijk getest.
4. Authentik levert registratie en groepsrechten. De beheerroute gebruikt TOTP en forward auth. Jellyfin gebruikt OIDC. Tijdens het testen bleek dat Jellyfin de interne Authentik-hostnaam vanuit de container moest kunnen oplossen.
5. Voor een interactieve kaart is Minecraft op dezelfde versie overgezet naar Paper en BlueMap. De wereld is vooraf geback-upt. Traefik bleef op poort 8083 aangesloten en MAP-01 is opnieuw uitgevoerd.
6. De statuspagina is getest met een tijdelijke stop en herstart van Jellyfin. De twee overige controles bleven reageren.

Kevin voerde de labconfiguratie, praktijktests en screenshots uit. Bij een volgende opstelling zou ik configuraties direct zonder secrets in de inleverrepo bijhouden en de toegangscontroles per wijziging vastleggen.

Gebruikte documentatie: [BlueMap](https://bluemap.bluecolored.de/wiki/getting-started/Installation.html) voor installatie, [Jellyfin](https://jellyfin.org/docs/general/server/transcoding/) voor Direct Play en [Tailscale](https://tailscale.com/docs/features/client/fast-user-switching) voor accountprofielen.

## Slotvraag

> Waarom hebben de publieke uitnodigingspagina, Jellyfin, de groepsgebonden wereldkaart en Minecraft verschillende beveiligingslagen nodig, en hoe voorkomen jullie dat registratie, VPN-toegang, een reverse proxy of een geslaagde login onbedoeld te veel vertrouwen geeft?

De **uitnodigingspagina** geeft kandidaten uitleg zonder aanmelding. Een persoonlijke uitnodiging laat een kandidaat registreren. Het nieuwe account komt eerst in de wachtgroep en krijgt pas servicerechten als een beheerder die toekent.

**Jellyfin** gebruikt Authentik via OIDC om de identiteit vast te stellen. Toegang is beperkt tot de mediagroep. Voor de **wereldkaart** laat Traefik Authentik de sessie en het lidmaatschap van de kaartgroep controleren voordat het verzoek naar BlueMap gaat. De firewall beperkt rechtstreekse toegang tot de webbackends, zodat verkeer via het bedoelde proxypad loopt.

**Minecraft** gebruikt een ander toegangspad. De Tailscale-policy bepaalt wie van buitenaf de spelpoort bereikt. De whitelist op de Minecraft-server bepaalt vervolgens welke speler de wereld in mag.

Elke laag geeft daarmee alleen de toegang die voor haar taak nodig is. Registratie geeft een account. VPN-toegang maakt bepaalde netwerkdiensten bereikbaar. De reverse proxy stuurt webverkeer door en past de ingestelde aanmeldcontrole toe. Een geslaagde login bevestigt de identiteit. Groepsrechten en de whitelist beslissen daarna welke diensten of acties voor die identiteit zijn toegestaan. Bij offboarding worden de toegekende rechten op de betreffende lagen weer ingetrokken.
