# PixelPeak Studios

Ch11-integratieopdracht Enterprise Networks. Het lab gebruikt drie Debian-VM’s op Proxmox voor webtoegang via Traefik, centrale aanmelding via Authentik en directe Minecraft-toegang via Tailscale.

| Onderdeel | Document |
|---|---|
| Architectuur en VM’s | [Overzicht](docs/architecture/overview.md), [resourcebudget](docs/architecture/resource-budget.md), [VM-inventaris](proxmox/vm-inventory.md) |
| Netwerk en toegang | [IP-plan](docs/network/ip-plan.md), [toegangsmatrix](docs/network/zones-access-matrix.md), [VPN](docs/access/tailscale-policy.md), [identiteit](docs/access/identity-access-matrix.md) |
| Installatie en beheer | [Runbook](docs/operations/installation-runbook.md), [procesdossier](docs/operations/process.md), [incidentrapport](docs/operations/incident-report.md) |
| Testen | [Acceptatietests](testing/acceptance-tests.md), [risicoregister](docs/testing/risk-register.md) |

Werkversie. De definitieve Compose-bestanden en geredigeerde configuraties worden nog geëxporteerd uit het lab.
