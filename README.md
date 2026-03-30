[![Python](https://img.shields.io/badge/python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![UV](https://img.shields.io/badge/uv-managed-4A90E2?logo=astral-sh&logoColor=white)](https://docs.astral.sh/uv/)
[![Status](https://img.shields.io/badge/status-in%20progress-orange)](https://www.python.org/)

# Projet de construction sismique

Prototype de vérification numérique de la période fondamentale de bâtiments R+3 en zone sismique, articulé autour de trois étapes : génération des données paramétrées, entraînement d’une régression linéaire et visualisation des concordances. Le dépôt est organisé pour séparer clairement les scripts, les données traitées, les livrables graphiques et les rapports professionnels.

## Arborescence canonique
- `scripts/` : scripts Python indépendants pour la génération des données, la modélisation et les graphiques.
- `data/` : sorties CSV (jeu de données d’entrée et prédictions de période) versionnées par étape.
- `graphes/` : visualisations exportées (nuage période mesurée vs prédite).
- `rapports/` : livrables rédigés qui documentent chaque étape de la chaîne.
- `pyproject.toml` & `uv.toml` : métadonnées et configuration pour `uv` afin de reproduire l’environnement.

## Flux opératoires (commandes scriptées)
1. Générer le dataset : `uv run generate-dataset` (alias `python -m scripts.generate_dataset`). Le fichier `data/dataset_parametres.csv` est écrasé avec un assemblage de 50 cas combinant hauteurs, superficies et zones III/IV.
2. Entraîner la régression : `uv run train-regression` (`python -m scripts.regression_lineaire`). Le modèle encode la zone sismique et produit `data/predictions_periode.csv` pour la comparaison.
3. Régénérer les graphiques : `uv run plot-graphe` (`python -m scripts.generer_graphes`). Le nuage `graphes/nuage_predit_mesure.png` juxtapose les périodes mesurées et prédites.

### Astuce `uv`
- `uv sync` installe les dépendances définies dans `pyproject.toml`.
- `uv lock` génère un verrou fiable des versions.
- Remplacez `python -m ...` par `uv run <script>` pour bénéficier du contrôle d’environnement et des dépendances verrouillées.

## Données & livrables
- Toutes les données intermédiaires se trouvent sous `data/` pour faciliter la traçabilité et la revue.
- Les graphes de sortie sont regroupés dans `graphes/` ; ils peuvent être régénérés après toute modification des données ou du modèle.

## Rapports professionnels
- `rapports/01-generation-donnees.md` : documentation formelle de la construction du dataset.
- `rapports/02-modele-regression.md` : annotations sur la préparation des données, le pipeline et les métriques du modèle.
- `rapports/03-visualisation.md` : description de la visualisation de la période mesurée vs prédite et des canaux de restitution.

## Maintenance recommandée
- Confirmez que `pyproject.toml` reste synchronisé avec `uv.lock` en exécutant régulièrement `uv lock` après avoir changé des dépendances.
- Utilisez `uv run` pour automatiser les scripts ; cela garantit que les bibliothèques sont résolues selon la configuration `uv.toml`.
