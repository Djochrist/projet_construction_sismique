# Étape 1 — Génération du jeu de données paramétrique

## Objectif
Construire une base cohérente et traçable pour valider la période fondamentale des bâtiments R+3 en zone sismique. Cette étape produit un dataset synthétique que les étapes suivantes consomment pour l’entraînement et la visualisation.

## Paramétrage retenu
- **Configuration géométrique fixe** : tous les cas décrivent un bâtiment R+3 (hauteur entre 11 et 14 m, deux largeurs fixes et cinq longueurs). Cela limite la variabilité à ce qui est suffisant pour distinguer les effets dimensionnels sans complexifier inutilement les calculs.
- **Zones sismiques III et IV** : la zone est alternée pour chaque combinaison dimensionnelle afin de mesurer l’impact de la classification sismique.
- **Sol de type S** : on conserve la simplification introduite dans l’exercice de référence pour garantir la comparabilité des résultats.
- **Constantes physiques** : densité volumique du béton à 25 kN/m³ et coefficient CT de 0,05 pour la formule empirique d’estimation de la période.

## Organisation du dataset
Le fichier `data/dataset_parametres.csv` contient les champs suivants :
1. `hauteur_totale_m`, `longueur_m`, `largeur_m` — dimensions principales du bâtiment.
2. `zone_sismique`, `type_de_sol`, `nb_etages` — caractéristiques réglementaires.
3. `surface_base_m2`, `dimension_d_m` — paramètres dérivés utiles pour les formules.
4. `periode_empirique_s`, `masse_kN`, `raideur_kN_m` — résultats des calculs dynamiques (période, masse estimée, raideur associée).

Les valeurs sont triées pour assurer une lecture stable (ordre : hauteur, longueur, largeur, zone) et le dataset totalise 50 cas.

## Génération reproducible
Le script dédié est `scripts/generate_dataset.py`. Il écrit directement dans `data/dataset_parametres.csv` et crée le dossier `data/` si besoin. Pour régénérer le fichier avec une configuration strictement identique, exécuter :

```
uv run generate-dataset
```

ou, en l’absence de `uv`,

```
python -m scripts.generate_dataset
```

Après l’exécution, le fichier CSV peut être inspecté pour valider la cohérence des périodes et des masses calculées.
