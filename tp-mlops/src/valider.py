import sys
import pandas as pd

fichier = sys.argv[1] if len(sys.argv) > 1 else 'data/transactions.csv'
df = pd.read_csv(fichier)

erreurs = []

# 1. Verifier les colonnes attendues
colonnes_attendues = [
    'montant',
    'anciennete',
    'nuit',
    'freq_24h',
    'fraude'
]

colonnes_manquantes = [
    col for col in colonnes_attendues if col not in df.columns
]

if colonnes_manquantes:
    erreurs.append(
        f"colonnes manquantes : {', '.join(colonnes_manquantes)}"
    )
else:
    # 2. Verifier les valeurs manquantes
    nb_manquantes = int(df.isna().sum().sum())

    if nb_manquantes > 0:
        erreurs.append(f"valeurs manquantes : {nb_manquantes}")

    # 3. Verifier que les montants sont strictement positifs
    montants_invalides = int((df['montant'] <= 0).sum())

    if montants_invalides > 0:
        erreurs.append(
            f"montants <= 0 : {montants_invalides} lignes"
        )

    # 4. Verifier que nuit contient uniquement 0 ou 1
    if not df['nuit'].isin([0, 1]).all():
        erreurs.append("nuit doit valoir 0 ou 1")

    # 5. Verifier que freq_24h est superieure ou egale a 1
    if (df['freq_24h'] < 1).any():
        erreurs.append("freq_24h doit etre >= 1")

    # 6. Verifier le taux de fraude entre 1 % et 50 %
    if len(df) == 0:
        erreurs.append("le fichier ne contient aucune ligne")
    else:
        taux_fraude = df['fraude'].mean()

        if not 0.01 <= taux_fraude <= 0.50:
            erreurs.append(
                f"taux de fraude invalide : {taux_fraude:.1%}"
            )

if erreurs:
    print('VALIDATION ECHOUEE')
    for erreur in erreurs:
        print(' -', erreur)
    sys.exit(1)

print(
    f'validation OK : {len(df)} lignes, '
    f'taux de fraude {df.fraude.mean():.1%}'
)
