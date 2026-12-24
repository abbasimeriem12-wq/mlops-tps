import os, yaml
from sklearn.model_selection import train_test_split
from donnees import charger_brut, preparer_donnees

p = yaml.safe_load(open('params.yaml'))['preparation']
X, y = preparer_donnees(charger_brut())
X['cible'] = y
tr, te = train_test_split(X, test_size=p['test_size'], random_state=p['random_state'])
os.makedirs('data/prepare', exist_ok=True)
tr.to_csv('data/prepare/train.csv', index=False)
te.to_csv('data/prepare/test.csv', index=False)
print('preparation :', len(tr), 'lignes train /', len(te), 'lignes test')
