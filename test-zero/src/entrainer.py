import yaml, joblib, pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier

p = yaml.safe_load(open('params.yaml'))['entrainement']
nom = p['algorithme']
h = p[nom]

tr = pd.read_csv('data/prepare/train.csv')
X, y = tr.drop(columns='cible'), tr['cible']

if nom == 'hist_gradient_boosting':
    m = HistGradientBoostingClassifier(max_iter=h['max_iter'],
                                       learning_rate=h['learning_rate'],
                                       max_depth=h['max_depth'], random_state=42)
elif nom == 'regression_logistique':
    m = make_pipeline(StandardScaler(),
                      LogisticRegression(max_iter=h['max_iter'], C=h['C']))
else:
    raise SystemExit(f'algorithme inconnu : {nom}')

m.fit(X, y)
joblib.dump(m, 'models/model.pkl')
print('entrainement :', nom, '-> models/model.pkl')
