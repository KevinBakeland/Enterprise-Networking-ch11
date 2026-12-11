# Risicoregister PixelPeak

Kans en impact zijn inschattingen voor dit lab. Kevin volgt de risico’s op als enige uitvoerder.

| ID | Risico en gevolg | Kans | Impact | Wat al gedaan is | Wat nog nodig is |
|---|---|---|---|---|---|
| R01 | Een gast bereikt interne diensten of beheerpoorten. | Onbekend | Hoog | De Jellyfin-backend en SSH waren vanaf de gewone laptop via wifi onbereikbaar. De docent bevestigde dat deze laptop als Guest-toestel dient. SEC-01 slaagde. | Herhaal SEC-01 bij wijzigingen aan de netwerktoegang. |
| R02 | Zelf aangeleverde aanmeldheaders geven toegang tot kaart of beheer. | Onbekend | Hoog | Beide routes gebruiken Authentik forward auth. De kaartbackend was rechtstreeks onbereikbaar bij de poortcontrole. | De afzonderlijke proef met aangeleverde aanmeldheaders is niet uitgevoerd. De backendcontroles en configuratiecontrole staan in het testverslag. |
| R03 | Een uitnodigingstoken of ander gevoelig gegeven komt in Git terecht. | Midden | Hoog | De VM-configuratie gebruikt lokale .env-bestanden en lege voorbeeldvelden in Git. | De IAM-04-screenshot toont het token van een geweigerde uitnodiging. Bevestig dat de uitnodiging ongeldig is en stem opruiming van het bewijs en de Git-geschiedenis af. |
| R04 | BlueMap-rendering vertraagt Minecraft of vult de schijf. | Midden | Hoog | BlueMap gebruikt één renderthread. Minecraft heeft 2 GB Java-heap en een containerlimiet van 2500 MB. De wereld is geback-upt vóór de migratie. | Beide delen één containerbudget. Meet CPU-, RAM- en schijfgebruik tijdens een render en stem de kaartlimieten af met de docent. |
| R05 | Authentik-uitval verhindert nieuwe aanmeldingen. | Midden | Hoog | FAIL-01 toont dat beschermde routes bij uitval gesloten bleven. De uitnodigingspagina werkte zodra haar eigen container draaide. | Controleer na herstel een nieuwe toegelaten en geweigerde aanmelding. |
| R06 | Een bestaande sessie behoudt toegang na intrekking van rechten. | Midden | Hoog | IAM-06 toont intrekking van kaarttoegang in een nieuwe sessie, Tailscale-toegang en whitelisttoegang. | Leg vast hoe bestaande sessies na offboarding worden gecontroleerd en beëindigd. |
| R07 | Uitval van edge01 maakt de webdiensten onbereikbaar. | Midden | Hoog | Traefik draait met herstartbeleid. De statuspagina controleert drie routes. | De statuspagina draait op dezelfde VM en valt bij VM-uitval ook weg. Gebruik dan de Proxmox-console voor diagnose. |
| R08 | De beheerapp of uitnodigingspagina blijft uit na een herstart. | Midden | Midden | De beheerapp is na een eerdere Bad Gateway handmatig hersteld. | Beide Compose-bestanden hebben restart op no. Leg de gewenste opstartprocedure vast en controleer beide containers vóór de demo. |
| R09 | HTTP-verkeer op het lokale labnetwerk kan worden afgeluisterd. | Midden | Hoog | Externe verbindingen over het tailnet gebruiken versleuteld Tailscale-verkeer. | Het lokale pad gebruikt HTTP. Beperk het gebruik tot het afgesproken labnetwerk en gebruik labaccounts. |
| R10 | Een ongewenste speler krijgt Minecraft-toegang. | Midden | Midden | Tailscale beperkt TCP/25565. Minecraft gebruikt een whitelist en online mode. RCON staat uit. | Trek bij offboarding zowel groepslidmaatschap als whitelisttoegang in. Zie IAM-06 en MC-02. |
| R11 | De omgeving kan na verlies van een VM niet volledig worden herbouwd. | Midden | Hoog | De gecontroleerde Compose-bestanden, Traefik-routes, DNS-regels en geselecteerde BlueMap-configuratie staan in Git. | Vul het runbook aan met de actieve Authentik-flows, permanente firewallregels en herstelstappen. |
| R12 | De statuspagina meldt dat de kaart beschikbaar is terwijl de kaartbackend onbereikbaar is. | Midden | Midden | De statuspagina controleert de kaartaanmeldroute op een redirect. | Controleer bij problemen ook of de kaart zelf opent voor een toegelaten kaartaccount. |

## Onderbouwing

- [Acceptatietestverslag](acceptance-tests.md)
- [Installatiehandleiding](../operations/installation-runbook.md)
- [Ontwerpbeslissingen](../architecture/decisions/ontwerpbeslissingen.md)
