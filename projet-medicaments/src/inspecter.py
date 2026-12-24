import pandas as pd

df = pd.read_excel('data/brut/ref-des-medicaments-cnops-2014.xlsx', engine='openpyxl')

print('Types :'); print(df.dtypes)
d = pd.to_numeric(df['DOSAGE1'], errors='coerce')
print('\nDOSAGE1 non numerique (hors manquants) :', int((d.isna() & df['DOSAGE1'].notna()).sum()))
print(df.loc[d.isna() & df['DOSAGE1'].notna(), 'DOSAGE1'].value_counts().head(10))
print('\nUNITE_DOSAGE1 :'); print(df['UNITE_DOSAGE1'].value_counts(dropna=False).head(10))
print('\nPrix nuls : PPV', int((df.PPV == 0).sum()), '| PH', int((df.PH == 0).sum()), '| PRIX_BR', int((df.PRIX_BR == 0).sum()))
print('\nFORME :'); print(df['FORME'].value_counts().head(8))
print('\nMolecules a une seule ligne :', int((df.groupby('DCI1')['CODE'].transform('count') == 1).sum()))
print('\nTaille de groupe par DCI (describe) :'); print(df.groupby('DCI1').size().describe())
