import numpy as np
from sklearn.model_selection import train_test_split
from donnees import charger_brut, preparer_donnees

X, y = preparer_donnees(charger_brut())
print('X :', X.shape, '| y :', y.shape)
print('valeurs manquantes :', int(X.isna().sum().sum()), '| infinis :', int(np.isinf(X).sum().sum()))
print('types :', set(X.dtypes.astype(str)))
print('cible :', y.value_counts().to_dict())
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42)
print('train / test :', len(Xtr), '/', len(Xte))
print(X.describe().round(2).T[['min', 'median', 'max']])
