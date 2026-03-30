"""Trace un seul graphique comparant périodes mesurées et prédîtes."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def tracer_nuage_predit_mesure(pred: pd.DataFrame, sortie: Path) -> None:
    plt.figure(figsize=(6, 6))
    plt.scatter(
        pred["periode_mesuree"],
        pred["periode_mesuree"],
        color="#1f77b4",
        label="période mesurée",
        s=40,
        alpha=0.8,
    )
    plt.scatter(
        pred["periode_mesuree"],
        pred["periode_predite"],
        color="#ff7f0e",
        label="période prédite",
        marker="x",
        s=50,
    )
    max_val = max(pred["periode_mesuree"].max(), pred["periode_predite"].max())
    min_val = min(pred["periode_mesuree"].min(), pred["periode_predite"].min())
    plt.plot(
        [min_val, max_val],
        [min_val, max_val],
        "k--",
        label="y = x (accord parfait)",
        linewidth=1,
    )
    plt.title("Comparaison périodes mesurée vs prédite")
    plt.xlabel("Période mesurée (s)")
    plt.ylabel("Période prédite (s)")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig(sortie)
    plt.close()


def main() -> None:
    projet = Path(__file__).resolve().parents[1]
    data_dir = projet / "data"
    graphes_dir = projet / "graphes"
    graphes_dir.mkdir(parents=True, exist_ok=True)
    preds = pd.read_csv(data_dir / "predictions_periode.csv")
    sortie = graphes_dir / "nuage_predit_mesure.png"
    tracer_nuage_predit_mesure(preds, sortie)
    print(f"Graphique `{sortie.name}` mis à jour dans {graphes_dir}/")


if __name__ == "__main__":
    main()
