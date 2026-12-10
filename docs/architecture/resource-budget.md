# Resourcebudget

| VM | vCPU | RAM | Bootschijf |
|---|---:|---:|---:|
| edge01 | 1 | 1,50 GiB | 10 GiB |
| media01 | 2 | 5,50 GiB | 28 GiB |
| game01 | 2 | 3,50 GiB | 12 GiB |
| Totaal | 5 | 10,50 GiB | 50 GiB |

PVE-01 bevat de meting in Proxmox. Minecraft gebruikt 2 GB Java-heap. Na de overstap naar Paper en BlueMap zijn het actuele Compose-geheugenlimiet en het verbruik tijdens renderen nog te verifiëren. BlueMap deelt de Minecraft-container, dus vraag hoe de docent de afzonderlijke kaart- en renderlimieten beoordeelt.
