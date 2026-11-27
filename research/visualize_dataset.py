from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================
# 1. PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = ROOT_DIR / "dataset" / "water_potability.csv"

OUTPUT_DIR = ROOT_DIR / "docs" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv(DATASET_PATH)

features = [
    "ph",
    "Turbidity",
    "Solids"
]


# ==========================================
# 3. VISUALIZATION
# ==========================================

sns.set_theme(style="whitegrid")

for feature in features:

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data=df,
        x=feature,
        kde=True,
        bins=30
    )

    plt.title(
        f"Distribution of {feature}"
    )

    plt.xlabel(feature)

    plt.ylabel("Frequency")

    plt.tight_layout()

    output_path = (
        OUTPUT_DIR
        / f"distribution_{feature}.png"
    )

    plt.savefig(
        output_path,
        dpi=300
    )

    plt.show()

    print(f"Saved: {output_path}")