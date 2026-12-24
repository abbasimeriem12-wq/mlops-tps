import time
import mlflow
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import f1_score, precision_score, recall_score

from donnees import charger_brut, preparer_donnees

X, y = preparer_donnees(charger_brut())
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42)

algos = {
    'regression_logistique': make_pipeline(StandardScaler(),
                                           LogisticRegression(max_iter=1000)),
    'knn': make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    'svm_rbf': make_pipeline(StandardScaler(), SVC(kernel='rbf', C=1.0)),
    'arbre_decision': DecisionTreeClassifier(max_depth=8, random_state=42),
    'hist_gradient_boosting': HistGradientBoostingClassifier(random_state=42),
}

mlflow.set_tracking_uri('http://127.0.0.1:5000')
mlflow.set_experiment('medicaments-exploration')

print(f"{'algorithme':26s} {'F1':>7s} {'precision':>10s} {'rappel':>8s} {'duree(s)':>9s}")
for nom, modele in algos.items():
    with mlflow.start_run(run_name=nom):
        debut = time.perf_counter()
        modele.fit(Xtr, ytr)
        duree = time.perf_counter() - debut
        pred = modele.predict(Xte)
        f1 = f1_score(yte, pred)
        prec = precision_score(yte, pred)
        rap = recall_score(yte, pred)
        mlflow.log_params({'algorithme': nom, 'nb_variables': X.shape[1]})
        mlflow.log_metrics({'f1': f1, 'precision': prec, 'rappel': rap,
                            'duree_entrainement_s': duree})
        mlflow.set_tags({'jeu_de_donnees': 'ref-des-medicaments-cnops-2014',
                         'source': 'data.gov.ma (CNOPS)'})
        print(f'{nom:26s} {f1:7.4f} {prec:10.4f} {rap:8.4f} {duree:9.2f}')
