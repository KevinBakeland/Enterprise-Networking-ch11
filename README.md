# PixelPeak Studios

**Enterprise Networks · Integratieopdracht hoofdstuk 11**

Drie Debian-VM’s op Proxmox vormen samen het lab van PixelPeak Studios. Medewerkers kijken video via Jellyfin, IT-beheerders openen een afgeschermde beheerpagina en toegelaten playtesters verbinden met Minecraft. De demo laat zien hoe netwerktoegang, aanmelding en applicatierechten samenwerken.

[Bekijk het architectuurschema](docs/architecture/overview.md) · [Open het testdossier](docs/testing/acceptance-tests.md) · [Toegang voor de docent](docs/access/docent-toegang.md)

## Demo

Gebruik het labnetwerk of het PixelPeak-tailnet voor de websites op `pixelpeak.test`. Voor de statuspagina heeft je toestel toegang nodig tot het labadres van `edge01`.

| Dienst | Openen | Wat je kunt tonen |
|---|---|---|
| Uitnodigingspagina | [join.pixelpeak.test](http://join.pixelpeak.test/) | Een kandidaat leest zonder login hoe een persoonlijke uitnodiging werkt. |
| Authentik | [auth.pixelpeak.test](http://auth.pixelpeak.test/) | Centrale aanmelding en de applicaties die bij je account horen. |
| Jellyfin | [jellyfin.pixelpeak.test](http://jellyfin.pixelpeak.test/) · [Direct naar SSO](http://jellyfin.pixelpeak.test/sso/OID/start/authentik) | Meld aan als `test-media` en toon **Direct afspelen** bij de testvideo. |
| Wereldkaart | [map.pixelpeak.test](http://map.pixelpeak.test/) | Meld aan met het kaartaccount en verken de Minecraft-wereld in BlueMap. |
| Beheerpagina | [admin.pixelpeak.test](http://admin.pixelpeak.test/) | Toon de aanmelding met TOTP als `test-it` en de weigering voor een playtester. |
| Minecraft Java | `minecraft.pixelpeak.test:25565` | Voeg het adres toe in **Multiplayer** en verbind met een toegelaten speler op de whitelist. |
| Statuspagina | [PixelPeak-status](http://10.20.27.161:8090/) | Toon hoe de Jellyfin-status verandert bij uitval en herstel. |

## Onder de motorkap

| VM | Rol |
|---|---|
| [edge01](edge01/README.md) | Traefik is de ingang voor de webdiensten. Dnsmasq verzorgt Split DNS voor het tailnet. De statuspagina controleert drie routes. |
| [media01](media01/README.md) | Jellyfin gebruikt OIDC via Authentik. De beheerpagina gebruikt forward auth met een IT-groep en TOTP. De uitnodigingspagina is bereikbaar zonder sessie. |
| [game01](game01/README.md) | Paper draait Minecraft, met een Tailscale-groepsregel voor externe spelers en een whitelist op de server. BlueMap is bereikbaar via Traefik en de Authentik-kaartgroep. |

## Resultaten en documentatie

- **Testbewijs** — [Jellyfin Direct Play](docs/testing/media/Schermafbeelding%202026-12-10%20200719.png), [interactieve wereldkaart](docs/testing/media/Schermafbeelding%202026-12-10%20191348.png) en [statuspagina tijdens Jellyfin-uitval](docs/testing/media/Schermafbeelding%202026-12-10%20193342.png). Het [testverslag](docs/testing/acceptance-tests.md) bevat ook de openstaande controles.
- **Architectuur** — [Ontwerpbeslissingen](docs/architecture/decisions/ontwerpbeslissingen.md), [resourcebudget](docs/architecture/resource-budget.md) en [VM-inventaris](proxmox/vm-inventory.md).
- **Netwerk en toegang** — [IP-plan](docs/network/ip-plan.md), [toegangsregelmatrix](docs/network/zones-access-matrix.md), [Tailscale-policy](docs/access/tailscale-policy.md) en [identiteitsrechten](docs/access/identity-access-matrix.md).
- **Installatie en beheer** — [Installatiehandleiding](docs/operations/installation-runbook.md), [procesdossier](docs/operations/process.md), [incidentrapport](docs/operations/incident-report.md) en [risicoregister](docs/testing/risk-register.md).
- **Eigen bijdrage** — [Bijdrageoverzicht en reflectie](bijdrageoverzicht.md).
