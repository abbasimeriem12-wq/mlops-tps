import joblib, numpy as np, pandas as pd
from sklearn.metrics import confusion_matrix

COUT_FN, COUT_FP = 1000, 50

te = pd.read_csv('data/prepare/test.csv')
m = joblib.load('models/model.pkl')
proba = m.predict_proba(te.drop(columns='fraude'))[:, 1]

def cout(seuil):
    tn, fp, fn, tp = confusion_matrix(te['fraude'], (proba >= seuil).astype(int)).ravel()
    return COUT_FN * fn + COUT_FP * fp, fn, fp

ref = cout(0.50)
print('seuil 0.50 :', ref)

meilleur = None
for s in np.arange(0.05, 0.951, 0.01):
    s = round(float(s), 2)
    c = cout(s)
    if meilleur is None or c[0] < meilleur[1][0]:
        meilleur = (s, c)

s, (c, fn, fp) = meilleur
print(f'meilleur seuil : {s} | cout {c} MAD | fraudes manquees {fn} | fausses alertes {fp}')
print(f'economie vs seuil 0.50 : {ref[0] - c} MAD ({(ref[0] - c) / ref[0]:.1%})')
