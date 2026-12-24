import numpy as np
import pandas as pd

CHEMIN_BRUT = 'data/brut/ref-des-medicaments-cnops-2014.xlsx'


def charger_brut(chemin=CHEMIN_BRUT):
    return pd.read_excel(chemin, engine='openpyxl')


def preparer_donnees(df):
    """Tableau brut -> (X numerique, y). La cible ne sert a aucune variable."""
    ppv = df['PPV'].astype(float)
    ph = df['PH'].astype(float)
    br = df['PRIX_BR'].astype(float)

    # dosage : texte invalide -> NaN, puis 0 + indicateur de valeur manquante
    dos = pd.to_numeric(df['DOSAGE1'], errors='coerce')

    # taux : "70%" -> 70.0
    taux = pd.to_numeric(
        df['TAUX_REMBOURSEMENT'].astype(str).str.replace('%', '', regex=False).str.strip(),
        errors='coerce')

    d = pd.DataFrame(index=df.index)
    # variables d'origine
    d['ppv'] = ppv
    d['ph'] = ph
    d['prix_br'] = br
    d['taux'] = taux
    d['dosage'] = dos.fillna(0.0)
    # variables construites
    d['dosage_manquant'] = dos.isna().astype(float)
    d['log_ppv'] = np.log1p(ppv)
    d['ratio_ppv_ph'] = (ppv / ph.where(ph > 0)).fillna(0.0)   # PH = 0 -> ratio 0
    # variables par groupe (molecule) : aucune n'utilise la cible
    par_dci = df.groupby('DCI1', sort=False)
    d['nb_pres_dci'] = par_dci['CODE'].transform('count')
    d['nb_noms_dci'] = par_dci['NOM'].transform('nunique')
    med = ppv.groupby(df['DCI1']).transform('median')
    d['ppv_rel_dci'] = (ppv / med.where(med > 0)).fillna(1.0)  # prix relatif a la molecule
    tmp = pd.DataFrame({'dci': df['DCI1'], 'dos': dos, 'forme': df['FORME']})
    d['nb_meme_dosage_forme'] = tmp.groupby(['dci', 'dos', 'forme'], dropna=False,
                                            sort=False)['dci'].transform('count')

    y = (df['PRINCEPS_GENERIQUE'] == 'G').astype(int)   # G = 1, P = 0
    return d.astype(float), y
