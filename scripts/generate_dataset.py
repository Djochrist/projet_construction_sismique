from itertools import cycle, product
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

fichier_cible = DATA_DIR / "dataset_parametres.csv"

# paramètres constants du projet
type_sol = 'S'  # reste sur le type de sol S comme demandé
nombre_etages = 3  # bâtiment R+3 constant pour rester conforme à l'énoncé
coeff_ct = 0.05  # coefficient CT pour la formule empirique du RPA
masse_volumique_beton = 25  # masse volumique simplifiée en kN/m³

# scénarios paramétriques
hauteurs = [11.0, 11.75, 12.5, 13.25, 14.0]
longueurs = [19.0, 21.5, 24.0, 26.5, 29.0]
largeurs = [14.0, 15.75]
zones_cycle = cycle(['III', 'IV'])

# création d'une liste pour accumuler les lignes
lignes = []  # espace mémoire pour les enregistrements
for hauteur, longueur, largeur in product(hauteurs, longueurs, largeurs):
    zone = next(zones_cycle)
    surface_sol = longueur * largeur  # surface de la base du bâtiment
    dimension_d = min(longueur, largeur)  # dimension de calcul D pour la formule empirique
    periode_empirique = min(coeff_ct * hauteur ** (3 / 4), 0.09 * hauteur / np.sqrt(dimension_d))  # formule empirique du RPA
    volume = surface_sol * hauteur  # volume total du bâtiment
    masse = masse_volumique_beton * volume  # masse totale estimée en kN
    raideur = 4 * np.pi ** 2 * masse / periode_empirique ** 2  # k = 4π²m / T²
    lignes.append({  # ajout d'une ligne de données
        'hauteur_totale_m': round(hauteur, 2),  # hauteur totale arrondie
        'longueur_m': round(longueur, 2),  # longueur arrondie
        'largeur_m': round(largeur, 2),  # largeur arrondie
        'zone_sismique': zone,  # zone sismique enregistrée
        'type_de_sol': type_sol,  # type de sol constant
        'nb_etages': nombre_etages,  # nombre d'étages constant
        'surface_base_m2': round(surface_sol, 2),  # surface en m²
        'dimension_d_m': round(dimension_d, 2),  # D pour la formule empirique
        'periode_empirique_s': round(periode_empirique, 3),  # période fondamentale estimée
        'masse_kN': round(masse, 2),  # masse totale estimée
        'raideur_kN_m': round(raideur, 2)  # raideur associée
    })

# conversion du jeu de données en DataFrame
    df = pd.DataFrame(lignes)

df.sort_values(
    ["hauteur_totale_m", "longueur_m", "largeur_m", "zone_sismique"],
    inplace=True,
)

df.to_csv(fichier_cible, index=False)
