"""Régression linéaire de la période fondamentale."""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


def charger_donnees(path: Path) -> pd.DataFrame:
    """Charger et vérifier la présence du dataset issu de l'étape 1."""
    if not path.exists():
        raise FileNotFoundError(f"Dataset introuvable : {path}")
    df = pd.read_csv(path)
    return df


def construire_modele() -> Pipeline:
    """Assembler un préprocesseur et la régression linéaire."""
    preprocesseur = ColumnTransformer(
        transformers=[
            (
                "zone",
                OneHotEncoder(drop="if_binary", sparse_output=False),
                ["zone_sismique"],
            ),
        ],
        remainder="passthrough",
    )
    retour = Pipeline(
        steps=[
            ("preprocesseur", preprocesseur),
            ("regression", LinearRegression()),
        ]
    )
    return retour


def evaluer_modele(model, X_train, X_test, y_train, y_test) -> dict:
    """Calculer et retourner les métriques d'erreur."""
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    mse_train = mean_squared_error(y_train, y_pred_train)
    mse_test = mean_squared_error(y_test, y_pred_test)
    metrics = {
        "rmse_train": mse_train ** 0.5,
        "rmse_test": mse_test ** 0.5,
        "r2_train": r2_score(y_train, y_pred_train),
        "r2_test": r2_score(y_test, y_pred_test),
    }
    return metrics, y_pred_test


def main() -> None:
    racine = Path(__file__).resolve().parents[1]
    data_dir = racine / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    chemin_dataset = data_dir / "dataset_parametres.csv"
    predictions_sortie = data_dir / "predictions_periode.csv"

    df = charger_donnees(chemin_dataset)
    colonnes_features = [
        "hauteur_totale_m",
        "longueur_m",
        "largeur_m",
        "zone_sismique",
    ]
    cible = "periode_empirique_s"

    X = df[colonnes_features]
    y = df[cible]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    pipeline = construire_modele()
    pipeline.fit(X_train, y_train)

    metrics, y_pred_test = evaluer_modele(pipeline, X_train, X_test, y_train, y_test)

    resultat = pd.DataFrame(
        {
            "periode_mesuree": y_test,
            "periode_predite": y_pred_test,
        }
    )
    resultat.to_csv(predictions_sortie, index=False)

    print("Évaluations (RMSE en secondes, R2 sans unité):")
    for nom, valeur in metrics.items():
        print(f"  {nom} = {valeur:.4f}")


if __name__ == "__main__":
    main()
