# IP-plan

| VM | Lab-IP | Tailscale-IP bekend uit de tests |
|---|---|---|
| edge01 | 10.20.27.161 | 100.110.190.37 |
| media01 | 10.20.27.162 | Nog op te nemen in de inventaris |
| game01 | 10.20.27.163 | 100.82.83.4 |

Split DNS laat Jellyfin en de kaart naar edge01 verwijzen en Minecraft naar game01. DNS-01 bevat de opvragingen. Subnetmasker en gateway overnemen uit de VM-configuratie.
