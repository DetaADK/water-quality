from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import confusion_matrix


# ==========================================
# 1. PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

RESULT_PATH = (
    ROOT_DIR
    / "research"
    / "evaluation_results.csv"
)

OUTPUT_DIR = ROOT_DIR / "docs" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. LOAD EVALUATION RESULTS
# ==========================================

df = pd.read_csv(RESULT_PATH)

actual = df["Actual"]

predicted = df["Predicted"]


# ==========================================
# 3. CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(
    actual,
    predicted,
    labels=[0, 1]
)


# ==========================================
# 4. HEATMAP
# ==========================================

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=[
        "Tidak Potable",
        "Potable"
    ],
    yticklabels=[
        "Tidak Potable",
        "Potable"
    ]
)

plt.title("Confusion Matrix - Fuzzy System")

plt.xlabel("Predicted Label")

plt.ylabel("Actual Label")

plt.tight_layout()

output_path = (
    OUTPUT_DIR
    / "confusion_matrix.png"
)

plt.savefig(
    output_path,
    dpi=300
)

plt.show()

print(f"Saved: {output_path}")

# ==========================================
# 5. FUZZY SCORE VS ACTUAL LABEL
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Actual",
    y="Fuzzy_Score"
)

plt.title(
    "Fuzzy Score Comparison Based on Actual Label"
)

plt.xlabel(
    "Actual Potability"
)

plt.ylabel(
    "Fuzzy Quality Score"
)

plt.xticks(
    [0, 1],
    ["Tidak Potable", "Potable"]
)

plt.tight_layout()

output_path = (
    OUTPUT_DIR
    / "fuzzy_score_comparison.png"
)

plt.savefig(
    output_path,
    dpi=300
)

plt.show()

print(f"Saved: {output_path}")