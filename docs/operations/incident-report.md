# Incidentrapport – Jellyfin SSO-fout

| Onderdeel | Vaststelling |
|---|---|
| Symptoom en impact | Een nieuwe aanmelding via Jellyfin SSO gaf een fout. De gebruiker kon via OIDC geen sessie starten. |
| Verwacht | Jellyfin bereikt de Authentik-provider en laat een toegelaten testgebruiker aanmelden. |
| Hypothesen | Controleer achtereenvolgens de proxyroute, de DNS-resolutie vanuit de Jellyfin-container en daarna de OIDC-configuratie. |
| Bewijs | De container kon auth.pixelpeak.test niet oplossen. JEL-01 en JEL-02 bevatten de hertest. |
| Oorzaak | DNS-resolutie van de interne Authentik-hostnaam vanuit de Jellyfin-container. |
| Oplossing | Voeg in de Jellyfin-Compose-configuratie een lokale hostkoppeling naar Traefik toe. |
| Postchecks | test-media kon aanmelden en afspelen. test-playtester kreeg geen toegang. |
| Preventie | Controleer na proxy-, DNS- of Compose-wijzigingen de naamresolutie vanuit de container en voer beide SSO-tests opnieuw uit. |
| Opvolging | Voeg de geredigeerde Compose-export en de controle toe aan het installatieproces. |
