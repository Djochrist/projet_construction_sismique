# Étape 2 — Régression linéaire sur la période fondamentale

## Objectif
Valider que les relations empiriques qui gouvernent la période fondamentale peuvent être reproduites par une régression linéaire simple. Le modèle, entraîné sur le dataset paramétrique, sert de contrôle de cohérence pour les calculs issus de l’étape 1.

## Données et prétraitement
Le dataset initial exploité est `data/dataset_parametres.csv`. Les caractéristiques retenues comme entrées sont `hauteur_totale_m`, `longueur_m`, `largeur_m` et `zone_sismique`. La zone est encodée à l’aide d’un `OneHotEncoder` pour conserver un format numérique exploitable par le modèle, tandis que les autres dimensions sont laissées en l’état (`remainder="passthrough"`). La cible est la période empirique calculée lors de la génération (`periode_empirique_s`).

Le jeu de données est scindé en 75 % pour l’entraînement et 25 % pour le test, ce qui permet d’évaluer la capacité du modèle à généraliser sur des cas qu’il n’a pas vus.

## Pipeline et métriques
Le pipeline combine le préprocesseur ci-dessus et un estimateur `LinearRegression`. Après entraînement, deux métriques principales sont calculées :
- **RMSE** (Root Mean Squared Error) pour mesurer l’écart moyen entre les périodes mesurées et prédites (en secondes).
- **R²** pour estimer la part de variance expliquée par le modèle.

Dans une exécution type, on relève une RMSE d’environ 0,0007 s en entraînement et 0,0006 s en test, et des scores R² supérieurs à 0,999 sur les deux partitions. Ces valeurs confirment que la relation empirique est bien capturée et que le modèle peut servir de second regard sur les calculs de dimensionnement dynamique.

## Export des résultats
Les prédictions calculées pour l’échantillon de test sont exportées vers `data/predictions_periode.csv`. Ce fichier constitue l’entrée de la prochaine étape (visualisation) et permet de comparer directement les périodes mesurées vs. prédites.

## Reproduction
Le script `scripts/regression_lineaire.py` orchestre l’entraînement et l’export.

```
uv run train-regression
```

ou

```
python -m scripts.regression_lineaire
```

Après exécution, inspectez `data/predictions_periode.csv` pour vérifier la cohérence des colonnes `periode_mesuree` et `periode_predite` avant de passer à l’étape de visualisation.
