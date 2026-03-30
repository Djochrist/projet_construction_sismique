# Étape 3 — Visualisation de la période mesurée vs prédite

## Objectif
Faciliter l’interprétation des résultats du modèle linéaire en superposant les périodes mesurées et prédites dans un nuage, afin d’identifier les écarts et de confirmer visuellement la qualité de la régression.

## Processus
1. `data/predictions_periode.csv` contient deux colonnes clés : `periode_mesuree` (valeurs issues de la formule empirique) et `periode_predite` (produites par le modèle entraîné à l’étape précédente).
2. Le script `scripts/generer_graphes.py` charge ce fichier, trace les deux séries (points bleus pour les valeurs mesurées, croix orange pour les valeurs prédites) et ajoute une diagonale `y = x` représentant l’accord parfait.
3. Le graphique est exporté sous `graphes/nuage_predit_mesure.png` avec une figure carrée, des axes annotés et une grille discrète pour faciliter la lecture.

## Interprétation
- Les points bleus alignés sur la diagonale montrent la précision du calcul empirique.
- Les croix oranges qui s’éloignent très peu de cette droite illustrent les erreurs locales du modèle (identifiables par leur projection verticale sur la diagonale).
- Les légendes et annotations permettent de décrypter rapidement si les écarts sont négligeables ou s’ils méritent un approfondissement dans la conception sismique.

## Régénération
Pour produire de nouveau le nuage après toute modification du dataset ou du modèle :

```
uv run plot-graphe
```

ou

```
python -m scripts.generer_graphes
```

L’image mise à jour se retrouve automatiquement dans `graphes/nuage_predit_mesure.png`.
