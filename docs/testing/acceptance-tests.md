# Acceptatietests PixelPeak Studios

Voorlopig testdossier, bijgewerkt op 8 december 2026. De test-ID's komen uit §7 van de opdracht.

Vul per uitgevoerde test de datum, uitvoerder, precondities en testrol, actie, verwacht en werkelijk resultaat, status en geredigeerd bewijs in. Voeg bij afwijkingen een issueverwijzing toe. 'Open' betekent dat de test nog moet worden uitgevoerd of bevestigd.

## Uitgevoerde tests

Datum en uitvoerder voor onderstaande tests nog aanvullen.

| ID | Precondities en actie | Verwacht | Waargenomen bewijs | Status |
|---|---|---|---|---|
| VPN-02 | Verbind vanaf Windows via Tailscale als lid van `group:minecraft` met `100.82.83.4:25565`. | TCP/25565 is bereikbaar. | De Minecraft-client maakte verbinding via het Tailscale-adres nadat de groepsconfiguratie was gecorrigeerd. | PASS |
| MC-01 | Join met een toegelaten testspeler op de whitelist via het Tailscale-adres. | De speler komt in de wereld. | De testspeler kon de server via Tailscale joinen. De lokale join op `10.20.27.163:25565` was eerder ook geslaagd. | PASS |

Tijdens de eerste VPN-test gaf `Test-NetConnection` de waarde `TcpTestSucceeded: False`. Docker meldde een gezonde container met poort 25565 op het labadres en het Tailscale-adres. Na correctie van een typefout in het account van `group:minecraft` lukte de Minecraft-verbinding. Issueverwijzing nog aanvullen als er een issue wordt aangemaakt.

![Minecraft-server zichtbaar in de serverlijst](media/Schermafbeelding%202026-12-08%20224239.png)

![Ingesteld Minecraft-serveradres](media/Schermafbeelding%202026-12-08%20224247.png)

### WEB-01 – Uitnodigingspagina lokaal en via Tailscale

Op 8 december 2026 opende Kevin vanaf Windows, verbonden met Tailscale, `http://join.pixelpeak.test/` in de browser. Split DNS gaf het Tailscale-adres van edge01 terug. De uitnodigingspagina opende zonder Authentik-login. **Tailscale-deel: PASS.**
Op 9 december 2026 testte Kevin vanaf Windows met Tailscale uitgeschakeld. Met `curl.exe --resolve "join.pixelpeak.test:80:10.20.27.161" http://join.pixelpeak.test/` ging het verzoek naar het labadres van Traefik op edge01. De server gaf `HTTP/1.1 200 OK` en de HTML met **Word PixelPeak-playtester** terug, zonder aanmelding. Het screenshot toont de uitvoer en de status **Tailscale: Disconnected**. **Status WEB-01: PASS.**

![Uitnodigingspagina in de browser](media/Schermafbeelding%202026-12-08%20194717.png)

![Uitnodigingspagina geeft HTTP 200 met Tailscale uit](media/Schermafbeelding%202026-12-09%20141406.png)

### DNS-01 – Split DNS

Op 8 december 2026 verbond Kevin vanaf Windows via Tailscale met `minecraft.pixelpeak.test:25565` in Minecraft Java. De verbinding via de hostnaam lukte. Op 9 december 2026 gaven de drie DNS-opvragingen via Windows PowerShell de verwachte A-records: Jellyfin en de wereldkaart verwijzen naar edge01 (100.110.190.37) en Minecraft naar game01 (100.82.83.4). **Status: PASS.**

![DNS-antwoorden voor Jellyfin, kaart en Minecraft](media/Schermafbeelding%202026-12-09%20141233.png)

### IAM-03 en IAM-04 – Registratie op uitnodiging

Uitgevoerd door Kevin op 8 december 2026. De registratietests zijn uitgevoerd in een privévenster.

| ID | Actie | Verwacht | Werkelijk resultaat | Status |
|---|---|---|---|---|
| IAM-03 | Registreer een kandidaat met een geldige, eenmalige uitnodiging en controleer het account in Authentik. | Authentik maakt een extern account aan in `pp-pending-players`. | Het externe account stond in `pp-pending-players`. | PASS |
| IAM-04 | Open de eenmalige uitnodiging opnieuw na de geslaagde registratie. | Authentik weigert de link vóór het registratieformulier. | De gebruikte link werd geweigerd. | PASS |
| IAM-04 | Open een uitnodigingslink met een ongeldig token. | Authentik weigert de link vóór het registratieformulier. | Het ongeldige token werd geweigerd. | PASS |
| IAM-04 | Open een testuitnodiging nadat de ingestelde vervaltijd voorbij is. | Authentik weigert de link vóór het registratieformulier. | De verlopen link werd geweigerd. De exacte vervaltijd kan later worden aangevuld. | PASS |

![IAM-04 – Authentik weigert een ongeldige uitnodiging](media/IAM-04-uitnodiging-geweigerd.png)

![Kandidaataccount in Authentik](media/Schermafbeelding%202026-12-08%20223912.png)

### IAM-01 – Admingroep en TOTP

Uitgevoerd door Kevin op 8 december 2026 via Tailscale. De adminpagina werd getest in aparte browsersessies.

| Testaccount | Actie en verwacht resultaat | Werkelijk resultaat | Status |
|---|---|---|---|
| `test-it` in `pp-it-admins` | Open `http://admin.pixelpeak.test/`, meld aan en bevestig met TOTP. De pagina opent na de extra controle. | Authentik vroeg om een TOTP-code en de adminpagina opende na bevestiging. | PASS |
| `test-media` buiten `pp-it-admins` | Open dezelfde URL en meld aan. Authentik weigert toegang. | Authentik weigerde toegang tot de adminpagina. | PASS |

Bij de eerste poging gaf de buitenpost `404` voor de aanmeldcontrole, terwijl het pingpad `204` gaf. Na koppeling van **PixelPeak Admin** aan de ingebouwde buitenpost werkte de toegangstest.

![Ingesteld TOTP-apparaat in Authentik](media/Schermafbeelding%202026-12-08%20234032.png)

![Authentik vraagt om een verificatiecode](media/Schermafbeelding%202026-12-08%20235250.png)

![Het Authentik-dashboard toont de tegel PixelPeak Admin](media/Schermafbeelding%202026-12-09%20155335.png)

Bij de hertest op 9 december gaf de beheerpagina eerst `Bad Gateway`. De admincontainer op `media01` stond op `Exited (255)`. Na het starten van de container opende de beheerpagina en bevestigde die toegang voor `test-it` in `pp-it-admins`.

![IAM-01 – PixelPeak Admin geeft test-it toegang](media/Schermafbeelding%202026-12-09%20155804.png)

![Authentik weigert het media-account](media/Schermafbeelding%202026-12-08%20235344.png)

### MAP-01 en MAP-02 – Toegang tot de wereldkaart

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows via Tailscale, in aparte incognitosessies.

| ID | Testaccount en actie | Verwacht | Werkelijk resultaat | Status |
|---|---|---|---|---|
| MAP-01 | Open `http://map.pixelpeak.test/` en meld aan als `test-map` in `pp-map-viewers`. | De gegenereerde kaart op game01 verschijnt via Traefik. | De kaart verscheen na het aanmelden. | PASS |
| MAP-02 | Open dezelfde URL en meld aan als `test-playtester`, buiten `pp-map-viewers`. | Authentik weigert toegang tot de kaart. | De playtester werd geweigerd. | PASS |

Op 10 december 2026 bevestigde de uitvoerder dat de interactieve BlueMap-kaart via `map.pixelpeak.test` werkte na aanmelding. De nieuwe kaart draait als BlueMap 5.13 op Paper 1.21.8. Traefik bereikt de webserver via `game01:8083`, dat Docker doorstuurt naar poort `8100` in de Minecraft-container. **Hertest MAP-01: PASS.**

![MAP-01 – Interactieve BlueMap-wereldkaart op map.pixelpeak.test](media/Schermafbeelding%202026-12-10%20191348.png)

Bij de hertest op 11 december 2026 opende BlueMap in een aparte incognitosessie met het kaartaccount. Authentik gaf voor test-playtester de melding **Verzoek is geweigerd**. **Hertest MAP-01 en MAP-02: PASS.**

![MAP-01 – BlueMap opent voor het kaartaccount](media/Schermafbeelding%202026-12-11%20192402.png)

![MAP-02 – Authentik weigert test-playtester bij de wereldkaart](media/Schermafbeelding%202026-12-11%20192304.png)

### JEL-01 en JEL-02 – Jellyfin via Authentik

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows via Tailscale, in aparte incognitosessies.

| ID | Testaccount en actie | Verwacht | Werkelijk resultaat | Status |
|---|---|---|---|---|
| JEL-01 | Meld via OIDC aan als `test-media` in `pp-media-users` en speel de testvideo af. | Authentik geeft toegang en Jellyfin speelt de video af. | Aanmelden en afspelen lukten. | PASS |
| JEL-02 | Meld via dezelfde OIDC-link aan als `test-playtester`, buiten `pp-media-users`. | Authentik weigert toegang tot Jellyfin. | De playtester werd geweigerd. | PASS |

Bij de eerste poging kon de Jellyfin-container `auth.pixelpeak.test` niet oplossen. Na toevoeging van een lokale hostkoppeling naar Traefik in Compose lukte de aanmelding.

![Testvideo speelt af in Jellyfin](media/Schermafbeelding%202026-12-09%20140048.png)

Bij de hertest op 10 december 2026 speelde `test-media` de testvideo af in Chrome. Het Jellyfin-controlepaneel meldde **Direct afspelen** voor de actieve sessie. De speler ontving het bronbestand zonder transcoding.

![JEL-01 – Direct afspelen voor test-media in Chrome](media/Schermafbeelding%202026-12-10%20200719.png)

![JEL-02 – Authentik weigert de playtester](media/Schermafbeelding%202026-12-09%20140158.png)

### FAIL-01 – Uitval van Authentik

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows via Tailscale. Authentik en de ingebouwde buitenpost werden tijdelijk gestopt.

| Onderdeel | Waarneming |
|---|---|
| Nieuwe Jellyfin-aanmelding | De SSO-link gaf `Error processing request`. Er werd geen nieuwe sessie geopend. |
| Adminpagina en wereldkaart | Beide routes gaven HTTP 500. De beschermde inhoud bleef afgeschermd. |
| Uitnodigingspagina | De eerste poging gaf `Bad Gateway` doordat de Nginx-container uit stond. Na het starten van alleen `join-page` opende de pagina weer. |

**Hertest: PASS.** De uitnodigingspagina opende terwijl Authentik nog uit stond. In de bestaande Jellyfin-sessie kon de testvideo nog afspelen. Na het opnieuw starten van Authentik lukte ook een nieuwe SSO-aanmelding met `test-media`.

De screenshots hieronder tonen de eerste poging. De geslaagde hertest van de uitnodigingspagina is hierboven beschreven.

![FAIL-01 – Fout bij het starten van Jellyfin SSO](media/Schermafbeelding%202026-12-09%20140843.png)

![FAIL-01 – Beheerpagina geeft HTTP 500](media/Schermafbeelding%202026-12-09%20140840.png)

![FAIL-01 – Wereldkaart geeft HTTP 500](media/Schermafbeelding%202026-12-09%20140834.png)

![FAIL-01 – Uitnodigingspagina geeft Bad Gateway vóór het starten van join-page](media/Schermafbeelding%202026-12-09%20140831.png)

### VPN-03 en MC-02 – Minecraft-toegang en RCON

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows via Tailscale en op game01.

| ID | Actie en verwacht resultaat | Werkelijk resultaat | Status |
|---|---|---|---|
| VPN-03 | Test met een tweede PixelPeak-tailnetaccount buiten `group:minecraft`. De uitnodigingspagina moet bereikbaar zijn en TCP/25565 moet worden geweigerd. | De uitnodigingspagina gaf `200 OK`. `Test-NetConnection` naar `100.82.83.4:25565` gaf `TcpTestSucceeded: False`. | PASS |
| MC-02 | Controleer de weigering van TCP/25565 voor het tweede account. Test met het hoofdaccount in `group:minecraft` TCP/25565 en TCP/25575. Controleer RCON ook in de serverconfiguratie. | Het tweede account bereikte TCP/25565 niet. Voor het hoofdaccount was TCP/25565 bereikbaar en TCP/25575 onbereikbaar. Op game01 stond `enable-rcon=false`. | PASS |

Bij de eerste poging was het Windows-profiel van het tweede account verbonden met zijn persoonlijke tailnet. Na aanmelding met dat account bij het PixelPeak-tailnet werkte de webcontrole en kon de weigering voor Minecraft worden bevestigd.

De VPN-03-hertest toont het tweede account verbonden met het PixelPeak-tailnet, `HTTP 200` voor de uitnodigingspagina en `TcpTestSucceeded: False` voor TCP/25565. Windows toonde `Wi-Fi` als gekozen interface voor die mislukte poorttest.

![VPN-03 – Uitnodigingspagina bereikbaar en Minecraft-poort onbereikbaar](media/Schermafbeelding%202026-12-09%20160020.png)

Voor MC-02 toont de controle in de draaiende Minecraft-container op `game01` dat `/data/server.properties` de regel `enable-rcon=false` bevat.

![MC-02 – RCON uitgeschakeld in de Minecraft-container](media/Schermafbeelding%202026-12-09%20160317.png)

![Tailscale toont het tweede account als lid](media/Schermafbeelding%202026-12-09%20144306.png)

![Apparatenoverzicht van het PixelPeak-tailnet](media/Schermafbeelding%202026-12-09%20144323.png)

### VPN-04 – Webtoegang, Jellyfin en SSH voor een playtester

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows met het Tailscale-account in `group:minecraft`. Verwacht werd dat de uitnodigingspagina opent, dat TCP/22 op het Tailscale-adres van edge01 onbereikbaar is en dat Jellyfin de Authentik-testgebruiker `test-playtester` weigert.

De uitnodigingspagina gaf `HTTP/1.1 200 OK`. `Test-NetConnection 100.110.190.37 -Port 22` gaf `InterfaceAlias: Tailscale`, `PingSucceeded: True` en `TcpTestSucceeded: False`. De Jellyfin-weigering is bevestigd in JEL-02 met `test-playtester`, buiten `pp-media-users`. **Status: PASS.**

**Bewijs:** gedeelde PowerShell-uitvoer voor de web- en SSH-controle en het resultaat van JEL-02.

![Uitnodigingspagina bereikbaar en TCP 22 onbereikbaar](media/Schermafbeelding%202026-12-09%20144451.png)

### PRX-02 – Jellyfin is rechtstreeks afgeschermd

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows. De healthcheck via `http://jellyfin.pixelpeak.test/health` moest slagen en een rechtstreekse TCP-verbinding met `10.20.27.162:8096` moest mislukken. Via Traefik gaf Jellyfin `HTTP/1.1 200 OK` met `Healthy`. De rechtstreekse poorttest liep via interface `wt0` en gaf `PingSucceeded: True` en `TcpTestSucceeded: False`. Bij de eerdere controle vanaf het labnetwerk kreeg edge01 rechtstreeks `200 OK` op de backend en kreeg game01 een timeout. **Status: PASS.**

**Bewijs:** gedeelde PowerShell-uitvoer van de twee controles.

![Jellyfin gezond via Traefik en TCP 8096 onbereikbaar](media/Schermafbeelding%202026-12-09%20144633.png)

### PRX-03 – Afgeschermde backend- en dashboardpoorten

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows via de labroute over `wt0`. Verwacht werd dat de vier rechtstreekse TCP-verbindingen mislukken en dat de uitnodigingspagina via Traefik bereikbaar blijft.

| Doel | Werkelijk resultaat |
|---|---|
| PostgreSQL op media01, TCP/5432 | `TcpTestSucceeded: False` |
| Uitnodigingsbackend op media01, TCP/8081 | `TcpTestSucceeded: False` |
| Kaartbackend op game01, TCP/8083 | `TcpTestSucceeded: False` |
| Traefik-dashboardpoort op edge01, TCP/8080 | `TcpTestSucceeded: False` |
| `http://join.pixelpeak.test/` via Traefik | `HTTP/1.1 200 OK` |

**Status: PASS.** Bewijs is de gedeelde PowerShell-uitvoer met vier TCP-tests en de HTTP-controle.

![Rechtstreekse poortcontroles en bereikbare uitnodigingspagina](media/Schermafbeelding%202026-12-09%20144936.png)

### WEB-02 – Segmentatie van de uitnodigingsbackend

De uitnodigingscontainer `join-page` draait op media01. De rechtstreekse HTTP-test naar `10.20.27.162:8081` gaf aanvankelijk vanaf edge01 en game01 `200 OK`. Nadat de ontbrekende Docker-firewallregel was toegevoegd, gaf edge01 opnieuw `200 OK` en game01 een timeout. Na herstart van media01 werd dezelfde uitkomst bevestigd. De negatieve TCP-test vanaf Windows is op 9 december 2026 ook bevestigd bij PRX-03. **Status: PASS.**

**Bewijs:** bevestigde curl-resultaten vanaf edge01 en game01, de actieve `DOCKER-USER`-regel en de gedeelde PowerShell-uitvoer bij PRX-03. De uitvoerder was Kevin.

### PRX-01 – Vijf webroutes via Traefik

Uitgevoerd door Kevin op 9 december 2026 vanaf Windows via Tailscale. Met curl.exe werden de vijf routes zonder browsersessie opgevraagd. Redirects werden niet gevolgd.

| Route | Verwacht | Werkelijk |
|---|---|---|
| `http://join.pixelpeak.test/` | 200 | 200 |
| `http://auth.pixelpeak.test/` | 200 of redirect | 302 |
| `http://jellyfin.pixelpeak.test/health` | 200 | 200 |
| `http://admin.pixelpeak.test/` | Redirect naar aanmelding | 302 |
| `http://map.pixelpeak.test/` | Redirect naar aanmelding | 302 |

**Status: PASS.** Bewijs is de gedeelde PowerShell-uitvoer met de vijf statusregels. De bestemmingen van de redirects zijn in deze curl-test niet vastgelegd. De eerdere browsertests bevestigen de aanmeldflows voor admin en kaart.

![HTTP-status van vijf webroutes](media/Schermafbeelding%202026-12-09%20145027.png)

### PVE-01 – Resourcebudget in Proxmox

Kevin controleerde op 9 december 2026 de Summary-tabbladen van de drie draaiende VM's en van `local-zfs`. De opdracht voorziet maximaal 5 CPU-kernen, 15 GB RAM en 75 GB opslag, met minstens 15 GB vrije opslag.

| VM | vCPU's | Toegewezen RAM | Bootschijf |
|---|---:|---:|---:|
| edge01 (100) | 1 | 1,50 GiB | 10 GiB |
| media01 (101) | 2 | 5,50 GiB | 28 GiB |
| game01 (102) | 2 | 3,50 GiB | 12 GiB |
| **Totaal** | **5** | **10,50 GiB** | **50 GiB** |

`local-zfs` toonde 15,62 GB in gebruik van 67,55 GB. Dat geeft ongeveer **51,93 GB vrij** op het moment van de controle. **Status: PASS.** Bewijs bestaat uit de drie VM-screenshots en de screenshot van `local-zfs`.

![Resourcegebruik van edge01](media/Schermafbeelding%202026-12-09%20145155.png)

![Resourcegebruik van media01](media/Schermafbeelding%202026-12-09%20145203.png)

![Resourcegebruik van game01](media/Schermafbeelding%202026-12-09%20145208.png)

![Opslaggebruik van local-zfs](media/Schermafbeelding%202026-12-09%20145229.png)

### MGT-01 – SSH-beheer met een sleutel

Kevin testte op 9 december 2026 vanaf Windows PowerShell met het beheeraccount `student`. De SSH-client gebruikte uitsluitend publickey-authenticatie en voerde op elke VM `hostname` uit. Verwacht werd dat alle drie de VM's hun eigen naam teruggaven.

| Labadres | Werkelijke uitvoer |
|---|---|
| `10.20.27.161` | `edge01` |
| `10.20.27.162` | `media01` |
| `10.20.27.163` | `game01` |

**Status: PASS.** De gedeelde screenshot toont de drie hostnamen. Eerdere pogingen zonder sleutel werden op alle drie de VM's geweigerd.

![SSH met sleutel geeft de drie hostnamen terug](media/Schermafbeelding%202026-12-09%20145419.png)

### IAM-05 – Rechten van een kandidaat in de wachtgroep

Kevin testte op 9 december 2026 in incognito met het externe Authentik-account dat alleen in `pp-pending-players` zit. Na de verwijzing naar Authentik en het aanmelden gaf elke route de melding **Verzoek geweigerd**.

| Webdienst | Werkelijk resultaat |
|---|---|
| Jellyfin via SSO | Verzoek geweigerd |
| Wereldkaart | Verzoek geweigerd |
| Adminpagina | Verzoek geweigerd |

**Status: PASS.** Voor de Minecraft-controle simuleerde het tweede Tailscale-account dezelfde kandidaatrol. Dat account staat buiten `group:minecraft`. Bij VPN-03 gaf de uitnodigingspagina `200 OK`, terwijl de rechtstreekse TCP-test naar `game01:25565` `TcpTestSucceeded: False` gaf. De verbinding werd dus al op netwerkniveau tegengehouden. De Minecraft-whitelist is bij deze poging niet afzonderlijk getest.

### IAM-06 – Toegang toekennen en intrekken

Kevin testte op 9 december 2026 met het externe kandidaataccount. Na toekenning van `pp-map-viewers` opende de wereldkaart. Na verwijdering uit die groep werd toegang in een nieuwe sessie geweigerd. Dat zijn de verwachte resultaten voor de wereldkaart. **Kaartdeel: PASS.** De uitvoerder bevestigde beide resultaten. Tijdens de tijdelijke kaarttoegang bleven Jellyfin en de adminpagina toegang weigeren.

Het tweede Tailscale-account kreeg na tijdelijke toevoeging aan `group:minecraft` toegang tot TCP/25565 (`True`). Na intrekking gaf dezelfde poorttest `False`. **Tailscale-deel: PASS.** Beide resultaten zijn door de uitvoerder bevestigd.

De uitvoerder bevestigde dat de Minecraft-speler na verwijdering uit de whitelist de server niet meer kon joinen. Na opnieuw toevoegen aan de whitelist lukte de join weer. **Status IAM-06: PASS.** De uitvoerder bevestigde beide whitelisteresultaten.

![Minecraft weigert een speler buiten de whitelist](media/Schermafbeelding%202026-12-09%20150937.png)

### VPN-01 – Jellyfin via Tailscale en Authentik

Op 9 december 2026 verbond de uitvoerder de Windows-laptop met het PixelPeak-tailnet via het tweede Tailscale-account met de rol Member. De uitvoerder bevestigde dat Jellyfin via de normale URL bereikbaar was en dat `test-media` via Authentik kon aanmelden en Jellyfin openen. **Status VPN-01: PASS.**

### SEC-01 – Toegang vanuit de Guest-zone

Op 9 december 2026 testte de uitvoerder vanaf Windows via `Wi-Fi` (`192.168.0.212`) met Tailscale uitgeschakeld. Zowel `10.20.27.162:8096` (Jellyfin-backend) als `10.20.27.161:22` (SSH-beheer) gaf `TcpTestSucceeded: False`. Beide poorten waren vanaf deze wifi-verbinding onbereikbaar. Beide TCP-verbindingen mislukten zoals verwacht. **Status SEC-01: PASS.**

### SEC-02 – Beheerpagina met een playtesteraccount

Op 9 december 2026 meldde de uitvoerder zich met het playtesteraccount aan bij Authentik voor `admin.pixelpeak.test`. Authentik gaf de melding **Verzoek geweigerd** en de beheerpagina bleef ontoegankelijk. **Status SEC-02: PASS.**

### MAP-03 – Rechtstreekse toegang tot de kaartbackend

De uitvoerder bevestigde dat de wereldkaart opende na aanmelding. De rechtstreekse verbinding met `10.20.27.163:8083` via `wt0` (`100.78.152.210`) gaf `PingSucceeded: True` en `TcpTestSucceeded: False`. **Backendcontrole: PASS.** De controle op zelf aangeleverde identity-headers is niet uitgevoerd.

Bij de BlueMap-hertest op 11 december 2026 gaf de kaartbackend op `10.20.27.163:8083` **HTTP 200** vanaf `edge01`. De actieve `DOCKER-USER`-keten op `game01` bevatte een DROP-regel voor doorgestuurd TCP-verkeer naar die hostpoort wanneer de bron afwijkt van `10.20.27.161` (edge01). **Backendcontrole MAP-03: PASS.**

![MAP-03 – Firewall beperkt de BlueMap-backend tot edge01](media/Schermafbeelding%202026-12-11%20194137.png)

![MAP-03 – BlueMap geeft HTTP 200 vanaf edge01](media/Schermafbeelding%202026-12-11%20194126.png)

### IAM-02 en MAP-03 – Configuratiecontrole van forward auth

De uitvoerder leverde de Traefik-configuratie van `edge01` aan. De hoofdrouters voor `admin.pixelpeak.test` en `map.pixelpeak.test` gebruiken elk hun eigen `forwardAuth`-middleware op de entrypoints `web` en `tailnet`. Beide middlewares verwijzen naar de Authentik-outpost en selecteren `X-Authentik-*` als antwoordheaders. De afzonderlijke outpostrouters zijn beperkt tot `/outpost.goauthentik.io/`. De praktijktest met zelf aangeleverde identity-headers is voor beide tests niet uitgevoerd.

Vanaf Windows gaven `admin.pixelpeak.test` en `map.pixelpeak.test` bij een verzoek zonder aanmeldsessie elk `HTTP 302`. Dit bevestigt dat beide routes een doorverwijzing geven. De HTTP-status alleen legt de bestemming van de doorverwijzing niet vast.

### STATUS-01 – Statuspagina toont uitval van Jellyfin

Uitgevoerd op 10 december 2026 door Kevin vanaf de Windows-laptop. De statuspagina draait op `edge01` en is bereikbaar op `http://10.20.27.161:8090/`. Bij elke controle vraagt ze de uitnodigingspagina, Jellyfin `/health` en de aanmeldroute van de wereldkaart op.

| Stap | Verwacht | Waargenomen |
|---|---|---|
| Open de statuspagina terwijl alle diensten draaien. | Alle drie tonen **Beschikbaar**. Het tijdstip van de controle is zichtbaar. | Screenshot om 19:33:18 toont drie keer **Beschikbaar**. |
| Stop de Jellyfin-container op `media01` met `sudo docker compose stop jellyfin`. Klik op **Opnieuw controleren**. | Jellyfin toont **Onbereikbaar**. De andere twee controles blijven **Beschikbaar**. Het controletijdstip wordt bijgewerkt. | Screenshot om 19:33:36 toont alleen Jellyfin als **Onbereikbaar** en toont het nieuwe tijdstip. |
| Start de Jellyfin-container met `sudo docker compose start jellyfin` en controleer opnieuw zodra Jellyfin klaar is. | Jellyfin toont opnieuw **Beschikbaar**. | De uitvoerder bevestigde dat Jellyfin weer correct werd weergegeven. |

**Status STATUS-01: PASS.**

![STATUS-01 – Alle drie de diensten beschikbaar](media/Schermafbeelding%202026-12-10%20193328.png)

![STATUS-01 – Jellyfin onbereikbaar terwijl de andere controles slagen](media/Schermafbeelding%202026-12-10%20193342.png)

### IAM-02 – Rechtstreekse toegang tot de beheerbackend

Op 11 december 2026 testte Kevin vanuit Windows een directe TCP-verbinding met de beheerbackend op `10.20.27.162:8082`. Windows gebruikte interface `wt0` met bronadres `100.78.152.210`. Ping slaagde en de TCP-verbinding mislukte. **Backendcontrole: PASS voor deze verbinding.**

![IAM-02 – TCP 8082 onbereikbaar vanaf de laptop](media/Schermafbeelding%202026-12-11%20192034.png)

De actieve DOCKER-USER-keten op media01 bevat DROP-regels voor doorgestuurd TCP-verkeer naar de oorspronkelijke hostpoorten 8082, 8096, 9000 en 8081 wanneer de bron afwijkt van edge01 (10.20.27.161). Dit ondersteunt de gemeten afscherming van de beheerbackend.

![IAM-02 – Firewallregels voor de backends op media01](media/Schermafbeelding%202026-12-11%20192658.png)
