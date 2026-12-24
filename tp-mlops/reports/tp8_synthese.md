# Synthese : le meme dossier, cinq outils (Mme Benali)

| Outil | P(fraude) | Deux causes principales | Forme | Exacte / approchee | Code |
|---|---|---|---|---|---|
| Foret + SHAP | 0,674 | nuit +0,298 ; montant +0,167 | probabilite | exacte | Python |
| Foret + LIME | 0,674 | montant +0,45 ; nuit +0,21 | regle | approchee | Python |
| EBM | 0,928 | nuit +4,36 ; montant +4,13 | log-cote | exacte | Python |
| Orange Explain | 0,78 | nuit +0,29 ; montant +0,25 | probabilite | approchee | aucun |
| H2O (GBM) | 0,811 | nuit +3,70 ; montant +2,68 | log-cote | exacte | Python + serveur |

Constat : nuit et montant dominent dans les cinq outils. Les valeurs different car
les modeles et les echelles different (probabilite ou log-cote). H2O explique un GBM
et non un XGBoost, car XGBoost est absent de l'installation.
