# Fiche modele - detection-fraude (foret du TP 3)

## Usage prevu
Signaler une transaction pour verification humaine. Le client recoit une raison et un contrefactuel.

## Usages exclus
Blocage definitif sans revue humaine (loi 09-08, art. 11). Octroi de credit.

## Donnees
transactions.csv, 5 000 lignes, 11,4 % de fraudes, version DVC du TP 4.

## Performances (test, 1 250 transactions)
F1 0.8636 - precision 0.8769 - rappel 0.8507.

## Explicabilite
SHAP (TreeExplainer) par decision ; graphiques globaux journalises dans MLflow.
Variables les plus influentes : montant, puis anciennete, nuit, freq_24h.

## Equite (groupe A/B fictif du TP)
Fausses alertes : A 1,08 % ; B 2,13 %. Variable proxy identifiee : anciennete.

## Alternatives interpretables mesurees
Logistique + log(montant) : F1 0.8593. EBM : F1 0.8538.

## Limites connues
- Les explications LIME sont instables pour anciennete et freq_24h : seules montant et nuit sont communicables au client.
- Un paiement de nuit est fortement penalise (SHAP +0,30 pour Mme Benali) : risque de fausses alertes pour les clients qui travaillent ou voyagent la nuit.
- Ecart de fausses alertes entre groupes (2,13 % contre 1,08 %), cause par la variable proxy anciennete.
- Dossiers limites (ex. 1 800 MAD, de nuit) : les modeles ne s'accordent pas (foret 0,67, EBM 0,93, arbre court 0,15).
- Groupe A/B fictif : l'equite reelle reste a mesurer sur des donnees reelles.
- Donnees synthetiques de 5 000 lignes : a revalider avant tout usage reel.

## Revue
Auteurs : Meriem abbasi - revue prevue dans 6 mois.
