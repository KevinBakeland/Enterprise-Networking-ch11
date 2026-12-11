# game01

Minecraft draait op Paper 1.21.8. BlueMap 5.13 toont de bestaande wereld in de browser. Minecraft is rechtstreeks beschikbaar op TCP/25565 voor de bedoelde netwerkroute en gebruikt daarnaast een whitelist. Traefik op edge01 publiceert de kaart via Authentik.

| Bestand | Functie |
|---|---|
| [compose.yml](compose.yml) | Paper, BlueMap-plug-in, portbindings en het persistente Minecraft-volume |
| [.env.example](.env.example) | Voorbeeldvariabelen voor de EULA en Minecraft-gebruikersnaam |
| [minecraft/server.properties](minecraft/server.properties) | Selectie van de actieve spelinstellingen, waaronder whitelist en RCON |
| [world-map/](world-map/) | Export van de instellingen voor de BlueMap-renderer en webserver |

De BlueMap-bestanden zijn configuratie-exporten. De plug-in leest de actieve bestanden onder `/data/plugins/BlueMap/` in het Minecraft-volume. Zie het [testverslag](../docs/testing/acceptance-tests.md) voor MAP-01 en MC-01 tot MC-02.
