import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

tr = pd.read_csv('data/prepare/train.csv')
X, y = tr.drop(columns='fraude'), tr['fraude']
print(tr.describe().round(2))
print()
print('correlation avec fraude :')
print(tr.corr().round(2)['fraude'])
print()
t = DecisionTreeClassifier(max_depth=4, min_samples_leaf=30, random_state=0).fit(X, y)
print(export_text(t, feature_names=list(X.columns)))
