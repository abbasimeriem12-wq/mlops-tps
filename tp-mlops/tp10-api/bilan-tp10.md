# TP 10 - Bilan

## Mesures (etapes 6 et 7)
| Mesure | req/s | mediane | p95 |
|---------------------------------|-------|---------|-----|
| Modele charge une seule fois | 13 | 56.0 ms | 231.1 ms |
| Modele recharge a chaque appel | 11 | 83.8 ms | 127.1 ms |
| 1 processus, 20 clients | 21 | 358 ms | 5851 ms |
| 2 processus, 20 clients | 54 | 361 ms | 622 ms |

## Securite (etapes 9 a 16)
| Pratique | Attaque | Brouillon | Version securisee |
|----------------------|--------------------|-----------|-------------------|
| 1 HTTPS | espion | cle et dossier lus en clair | octets chiffres illisibles |
| 2 Cle d'API | dictionnaire | cle admin trouvee en 11 essais | 14 essais, echec |
| 3 Secrets | docker history | ENV API_KEY visible | aucune cle dans l'image |
| 4 Validation | entrees piegees | 3 x 200 absurdes, 3 x 500 | 6 x 422 |
| 5 Limite de debit | 100 requetes | 100 x 200 | 60 x 200, 40 x 429 |
| 6 Erreurs discretes | montant = abc | 500, 5431 car., chemin et code | 422, 151 car. |
| 7 Sans privileges | touch dans models/ | root, fichier cree | app, Permission denied |
| 8 Journal | lecture des logs | cle et donnees en clair | id, version, proba, duree |
