| Critere              | Manuel (TP 3) | H2O AutoML | FLAML |
|----------------------|---------------|------------------|-------|
| F1 sur le jeu test   | 0.8669 | 0.8623 | 0.8359 |
| Modele retenu        | foret 300 | Stacked Ensemble | lgbm |
| Latence mediane      | non mesuree | 481.3 ms | 15.9 ms |
| Latence p95          | non mesuree | 1676.9 ms | 108.8 ms |
| Taille du modele     | 7.8 Mo | 5.1 Mo | 45 Ko |
| Dependances en prod  | Python | Python + Java + serveur H2O | Python |
| Explicabilite        | moyenne : 300 arbres, importance des variables | faible : ensemble de modeles + meta-modele | moyenne : un seul modele, importance des variables |

Rapport de latence H2O / FLAML : environ 30 fois.
