# PixelPeak Studios

Integratieopdracht Enterprise Networks, hoofdstuk 11. Voor PixelPeak Studios heb ik een lab opgezet waarin medewerkers media kunnen bekijken, IT-beheerders een afgeschermde beheerpagina kunnen openen en goedgekeurde playtesters op een Minecraft-server kunnen spelen. De verschillende diensten gebruiken toegangsregels die bij hun functie passen.

## Openen tijdens de presentatie

Gebruik het labnetwerk of het PixelPeak-tailnet voor de websites op `pixelpeak.test`. Voor de statuspagina heeft je toestel toegang nodig tot het labadres van `edge01`.

| Dienst | Link of adres | Wat je kunt tonen |
|---|---|---|
| Uitnodigingspagina | [join.pixelpeak.test](http://join.pixelpeak.test/) | Uitleg voor kandidaat-playtesters zonder aanmelding |
| Authentik | [auth.pixelpeak.test](http://auth.pixelpeak.test/) | Centrale aanmelding en applicaties |
| Jellyfin | [Aanmelden via Authentik](http://jellyfin.pixelpeak.test/sso/OID/start/authentik) · [Jellyfin openen](http://jellyfin.pixelpeak.test/) | Als `test-media` aanmelden en een testvideo direct afspelen |
| Wereldkaart | [map.pixelpeak.test](http://map.pixelpeak.test/) | In de interactieve BlueMap-kaart zoomen en bewegen met een kaartaccount |
| Beheerpagina | [admin.pixelpeak.test](http://admin.pixelpeak.test/) | Toegang voor `test-it` met TOTP en weigering voor een playtester |
| Statuspagina | [PixelPeak-status](http://10.20.27.161:8090/) | Beschikbaarheid van de uitnodigingspagina, Jellyfin en de aanmeldroute van de kaart |
| Minecraft Java | `minecraft.pixelpeak.test:25565` | Voeg het adres toe in **Multiplayer** en verbind met een toegelaten en gewhitelist account |

## Hoe het lab is opgebouwd

- **edge01** draait Traefik, DNS en de statuspagina. Traefik stuurt webverkeer naar de juiste dienst.
- **media01** draait Jellyfin, Authentik, PostgreSQL, de beheerpagina en de uitnodigingspagina. Jellyfin gebruikt OIDC. Voor de beheerpagina controleert Authentik via Traefik de IT-groep en TOTP.
- **game01** draait Minecraft op Paper en de interactieve wereldkaart via BlueMap. De kaart is via Traefik en Authentik beschermd. Minecraft-spelverkeer gaat rechtstreeks naar de gameserver, met een Tailscale-groepsregel en een Minecraft-whitelist voor externe spelers.

## Screenshots

**Interactieve wereldkaart** · BlueMap op `map.pixelpeak.test`.

![Interactieve BlueMap-wereldkaart](docs/testing/media/Schermafbeelding%202026-12-10%20191348.png)

**Statuspagina tijdens een uitvaltest** · Jellyfin is onbereikbaar terwijl de andere twee controles slagen.

![Statuspagina met alleen Jellyfin onbereikbaar](docs/testing/media/Schermafbeelding%202026-12-10%20193342.png)

## In deze map

- [Configuratie van edge01](edge01/README.md), [media01](media01/README.md) en [game01](game01/README.md).
- [Toegang voor de docent](docs/access/docent-toegang.md) met de benodigde demorollen.

- [Architectuur](docs/architecture/overview.md), [resourcebudget](docs/architecture/resource-budget.md) en [VM-inventaris](proxmox/vm-inventory.md).
- [IP-plan](docs/network/ip-plan.md), [toegangsregelmatrix](docs/network/zones-access-matrix.md), [Tailscale-policy](docs/access/tailscale-policy.md) en [identiteitsrechten](docs/access/identity-access-matrix.md).
- [Installatiehandleiding](docs/operations/installation-runbook.md), [procesdossier](docs/operations/process.md), [incidentrapport](docs/operations/incident-report.md) en [risicoregister](docs/testing/risk-register.md).

- [Acceptatietestverslag](docs/testing/acceptance-tests.md) met testresultaten en bewijs voor toegang, afscherming en uitval.
- [Screenshots bij de tests](docs/testing/media/), onder meer voor Jellyfin Direct Play, BlueMap, Proxmox en de statuspagina.
- [Ontwerpbeslissingen](docs/architecture/decisions/ontwerpbeslissingen.md) met de reden en het testbewijs per keuze.
- [Mijn bijdrage en reflectie](bijdrageoverzicht.md).

De openstaande verificaties voor de Guest-zone en de aanmeldheaders staan in het testverslag.
