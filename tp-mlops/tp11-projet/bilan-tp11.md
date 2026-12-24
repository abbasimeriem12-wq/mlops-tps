# TP 11 - Bilan
Parcours mobile : Flutter    Appareil : navigateur (Chrome)

## Contrat (etape 3)
| Champ envoye | Type | Bornes | | Champ renvoye | Type |
|--------------|------|--------|---|---------------|------|
| montant | decimal | >0, <=1000000 | | fraude | booleen |
| anciennete | entier | 0 a 600 | | probabilite | nombre |
| freq_24h | entier | 0 a 500 | | version_modele | texte |
| nuit | entier | 0 ou 1 | | id_requete | texte |
Codes : 200 succes, 401 cle invalide, 422 donnees refusees, 429 plus de 60 requetes/min

## Flask et Django (etapes 4 a 9)
| Test | Flask v1 | Flask v2 | Django |
|---------------------------|----------|----------|--------|
| Mme Benali | 0.6738 | 0.6738 | 0,6738 ref ccad3cfd |
| montant = -5 | 0.0011 (absurde) | Valeur hors bornes | refuse par le formulaire |
| API arretee | (sans objet) | (sans objet) | Service de prediction indisponible |

## Plan de tests (etape 17)
| # | Test | Message attendu | Obtenu | Capture |
|---|-----------------------|-----------------------------------------|--------|---------|
| 1 | Mme Benali | verdict, 0.6738, version, reference | OK | |
| 2 | montant = -5 | Donnees saisies invalides. | OK | |
| 3 | mauvaise cle | Application non autorisee. | OK | |
| 4 | conteneur arrete | Pas de connexion / Service indisponible | OK | |
| 5 | API muette | Le service ne repond pas, reessayez. | OK | |
| 6 | sans CORS (web) | Pas de connexion au service. | OK | |
| 7 | Django, montant -5 | refuse, aucune ligne dans le journal | OK | |
| 8 | mode avion (tel.) | Pas de connexion au service. | sans objet (navigateur) | |

## Trace (etape 16)
Reference application : c467eb0a   Reference Django : e2299eaf   Lignes du journal : 3
