import subprocess, sys, json, yaml, joblib, pandas as pd
import mlflow, mlflow.sklearn

P = yaml.safe_load(open('params.yaml'))
nom = P['entrainement']['algorithme']
mlflow.set_tracking_uri('http://127.0.0.1:5000')
mlflow.set_experiment('medicaments-pipeline')

# types declares comme surs : on a entraine nous-memes ce modele
TYPES_SURS = ['sklearn.ensemble._hist_gradient_boosting.predictor.TreePredictor']

with mlflow.start_run(run_name=f'pipeline-{nom}'):
    for etape in ['preparer', 'entrainer', 'evaluer']:
        with mlflow.start_run(run_name=etape, nested=True):
            subprocess.run([sys.executable, f'src/{etape}.py'], check=True)
    mets = json.load(open('reports/metrics.json'))
    mlflow.log_params({'algorithme': nom,
                       **P['preparation'],
                       **{f'{nom}.{k}': v for k, v in P['entrainement'][nom].items()}})
    mlflow.log_metrics(mets)
    mlflow.log_artifact('reports/confusion.png')
    seuil = P['validation']['seuil_f1']
    if mets['f1'] >= seuil:
        modele = joblib.load('models/model.pkl')
        exemple = pd.read_csv('data/prepare/test.csv').drop(columns='cible').head(5).astype('float64')
        mlflow.sklearn.log_model(modele, name='model',
                                 registered_model_name='medicament-generique',
                                 input_example=exemple,
                                 skops_trusted_types=TYPES_SURS)
        mlflow.set_tag('statut', 'accepte')
        print(f"modele accepte (F1 {mets['f1']} >= {seuil}) et enregistre")
    else:
        mlflow.set_tag('statut', 'refuse')
        raise SystemExit(f"modele refuse : F1 {mets['f1']} < seuil {seuil}")
