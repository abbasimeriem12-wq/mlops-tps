import mlflow, pandas as pd
from mlflow import MlflowClient

mlflow.set_tracking_uri('http://127.0.0.1:5000')
c = MlflowClient()
NOM = 'medicament-generique'

# 1. versions et F1
versions = sorted(c.search_model_versions(f"name='{NOM}'"), key=lambda v: int(v.version))
f1 = {}
print('Versions au registre :')
for v in versions:
    f1[v.version] = c.get_run(v.run_id).data.metrics.get('f1')
    print(f'  version {v.version} | F1 {f1[v.version]:.4f}')

# 2. alias : meilleure F1 (la plus recente en cas d'egalite) -> production, version 4 -> staging
meilleure = max(versions, key=lambda v: (round(f1[v.version], 4), int(v.version))).version
candidate = versions[-1].version
if candidate == meilleure:
    raise SystemExit('la candidate staging doit etre differente de la meilleure version')
c.set_registered_model_alias(NOM, 'production', meilleure)
c.set_registered_model_alias(NOM, 'staging', candidate)
c.update_model_version(NOM, meilleure,
    description='Hist Gradient Boosting 200 iter, profondeur 6 - meilleur F1 du registre')
print(f'\nproduction -> v{meilleure} | staging -> v{candidate}')

# 3. chargement par alias : ce code ne change jamais
def version_qui_repond():
    return c.get_model_version_by_alias(NOM, 'production').version

X = pd.read_csv('data/prepare/test.csv').drop(columns='cible').head(2).astype('float64')
modele = mlflow.pyfunc.load_model(f'models:/{NOM}@production')
print('\nPrediction (alias production, v' + version_qui_repond() + ') :', modele.predict(X).tolist())

# 4. promotion puis retour arriere
print('\n--- promotion ---')
c.set_registered_model_alias(NOM, 'production', candidate)
m = mlflow.pyfunc.load_model(f'models:/{NOM}@production')
print('production repond avec la version', version_qui_repond(), ':', m.predict(X).tolist())

print('--- retour arriere ---')
c.set_registered_model_alias(NOM, 'production', meilleure)
m = mlflow.pyfunc.load_model(f'models:/{NOM}@production')
print('production repond avec la version', version_qui_repond(), ':', m.predict(X).tolist())
