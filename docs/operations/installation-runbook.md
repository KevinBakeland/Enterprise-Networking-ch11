# PixelPeak opnieuw opzetten

Met deze repository kun je dezelfde diensten en toegangsregels op drie Debian-VM’s opzetten. Begin met een lege omgeving en maak je eigen labaccounts en geheimen aan. De bestaande Minecraft-wereld en Jellyfin-library van het schoollab zijn lokale data.

## 1. Bereid de VM’s en het netwerk voor

Gebruik het [VM-overzicht](../../proxmox/vm-inventory.md), het [resourcebudget](../architecture/resource-budget.md) en het [IP-plan](../network/ip-plan.md). Installeer op elke VM Git, Docker Engine en Docker Compose v2. Controleer `docker compose version` en dat SSH-beheer met een sleutel werkt.

Clone de repository op elke VM met een account dat leesrechten heeft.

```bash
git clone https://github.com/KevinBakeland/Enterprise-Networking-ch11.git ~/pixelpeak
```

Voeg de drie VM’s toe aan je eigen Tailscale-netwerk. Gebruik de [Tailscale-policybeschrijving](../access/tailscale-policy.md) voor de toegang tot de webproxy, DNS en Minecraft. Noteer de nieuwe Tailscale-adressen van edge01 en game01. De gepubliceerde IP-adressen horen bij het oorspronkelijke lab. Pas bij andere adressen de Compose-poortbindingen, Traefik-backendadressen, Jellyfin-hostkoppeling, dnsmasq-records, statuspagina en firewallregels op elkaar aan. Behoud de hostnamen onder `pixelpeak.test` of pas ook de Authentik-providerinstellingen aan.

Installeer dnsmasq op edge01 en gebruik [dnsmasq.conf](../../edge01/dns/dnsmasq.conf) als basis voor de actieve configuratie. Stel in Tailscale Split DNS voor `pixelpeak.test` in met edge01 als nameserver. Controleer vóór het publiceren van backendpoorten het [toegangsbeleid](../network/zones-access-matrix.md). De firewall moet de backendpoorten op media01 en de kaartpoort op game01 beperken tot edge01.

## 2. Start de webdiensten

Voer deze opdrachten uit op de aangegeven VM, vanuit de clone op die VM. Vul bij Authentik een nieuw PostgreSQL-wachtwoord en een nieuwe serverkey in. Houd de echte waarden in het lokale `.env`-bestand.

**media01**

```bash
cd ~/pixelpeak/media01/authentik
cp -n .env.example .env
chmod 600 .env
nano .env
sudo docker compose up -d

cd ~/pixelpeak/media01
sudo docker compose up -d
cd adminapp
sudo docker compose up -d
cd ../jellyfin
mkdir -p media
sudo docker compose up -d
```

Plaats een legaal testbestand in `media01/jellyfin/media/` en voeg `/media` toe als Jellyfin-library.

**edge01**

```bash
cd ~/pixelpeak/edge01
sudo docker compose up -d
cd statuspagina
sudo docker compose up -d
```

De [proxyconfiguratie](../access/reverse-proxy.md) beschrijft de hostnamen en bestemmingen. De statuspagina staat in het oorspronkelijke lab op `http://10.20.27.161:8090/`.

## 3. Richt Authentik en Jellyfin in

Maak in Authentik de groepen en lokale testaccounts uit de [identiteitsmatrix](../access/identity-access-matrix.md). Richt de [uitnodigingsflow](../access/enrollment-lifecycle.md) in zodat een nieuw account in de wachtgroep terechtkomt. Maak voor kaart en beheer afzonderlijke forward-auth-providers, koppel ze aan de ingebouwde outpost en bind de juiste groepen. Voor de beheerroute is TOTP vereist.

Maak voor Jellyfin een OIDC-provider met callback `http://jellyfin.pixelpeak.test/sso/OID/redirect/authentik`. Configureer de Jellyfin SSO-plug-in met providernaam `authentik`, de providergegevens uit je eigen Authentik-installatie en de bedoelde mediagroep. Test de aanmelding via `/sso/OID/start/authentik`.

## 4. Start Minecraft en BlueMap op game01

```bash
cd ~/pixelpeak/game01
cp -n .env.example .env
nano .env
sudo docker compose up -d
sudo docker compose logs --tail 60 minecraft
```

Vul je eigen Minecraft-gebruikersnaam in en zet de EULA op TRUE nadat je die hebt aanvaard. Laat BlueMap bij de eerste start de configuratie onder `/data/plugins/BlueMap/` aanmaken. Neem de gewenste instellingen over uit [world-map/](../../game01/world-map/), waaronder poort 8100 en één renderthread. Zet `accept-download` aan als je de download van de vereiste Minecraft-bestanden aanvaardt. Herstart daarna de service. De Compose-configuratie bewaart de wereld in het benoemde volume. Ze stuurt hostpoort 8083 door naar BlueMap op poort 8100.

## 5. Controleer de nieuwe installatie

Gebruik de [README](../../README.md) voor de links en het [acceptatietestverslag](../testing/acceptance-tests.md) voor de verwachte resultaten. Controleer eerst DNS en de proxy, daarna de toegelaten en geweigerde rollen, Minecraft met whitelist en de statuspagina bij een tijdelijke Jellyfin-uitval.

De herbouw vanaf lege VM’s is nog niet uitgevoerd. De permanente firewallconfiguratie, de exacte Authentik-flowbindingen en de actieve Tailscale-policy moeten nog als gecontroleerde, geredigeerde configuratie of in volledige stappen worden opgenomen.
