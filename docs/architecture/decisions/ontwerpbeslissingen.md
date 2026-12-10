# Ontwerpbeslissingen

Deze keuzes bepalen hoe de diensten van PixelPeak bereikbaar zijn en waar de toegangscontrole gebeurt.

| Keuze | Reden | Controle |
|---|---|---|
| Drie VM’s met gescheiden rollen | edge01 verzorgt de toegang, media01 draait de media- en aanmelddiensten en game01 draait Minecraft en de kaart. Zo kunnen we per rol toegangsregels en resources instellen | PVE-01, PRX-03 |
| Traefik voor webroutes | Eén ingang voor de webdiensten en afscherming van rechtstreekse backendpoorten | PRX-01, PRX-02, WEB-02 |
| OIDC voor Jellyfin en forward auth voor kaart en beheer | Jellyfin maakt een eigen sessie via OIDC. Traefik laat verzoeken voor de kaart en beheerpagina eerst controleren door Authentik. De kaart vereist de kaartgroep. De beheerpagina vereist de IT-groep en TOTP | JEL-01, JEL-02, IAM-01, MAP-01, MAP-02 |
| Tailscale-groep en Minecraft-whitelist | De VPN-policy begrenst de bereikbaarheid van de gamepoort. De whitelist beslist welke Minecraft-speler de wereld in mag | VPN-02, VPN-03, MC-01, IAM-06 |
| Paper en BlueMap voor de wereldkaart | Via BlueMap kun je de bestaande wereld interactief bekijken. De kaart draait in de Minecraft-container en deelt daardoor CPU en RAM met de gameserver | MAP-01, MAP-03 |
| Statuspagina op edge01 | De pagina toont per dienst een status en het controletijdstip. Tijdens de uitvaltest was alleen Jellyfin onbereikbaar | STATUS-01 |

Zie het [acceptatietestverslag](../../testing/acceptance-tests.md) voor de uitgevoerde controles en de openstaande tests.
