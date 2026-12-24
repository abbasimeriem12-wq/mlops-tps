import pandas as pd

df = pd.read_excel('data/brut/ref-des-medicaments-cnops-2014.xlsx', engine='openpyxl')

print('Dimensions :', df.shape)
print('\nColonnes :', list(df.columns))
print('\nValeurs manquantes par colonne :')
print(df.isna().sum())
print('\nRepartition de la cible (P = princeps, G = generique) :')
print(df['PRINCEPS_GENERIQUE'].value_counts())
print('\nTaux de remboursement :')
print(df['TAUX_REMBOURSEMENT'].value_counts())
print('\nPrix public (PPV) :')
print(df['PPV'].describe())
print('\nNombre de molecules (DCI1) :', df['DCI1'].nunique())
