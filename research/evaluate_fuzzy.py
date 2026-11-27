
import sys
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


# ==========================================
# 1. PROJECT PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT_DIR))

DATASET_PATH = ROOT_DIR / "dataset" / "water_potability.csv"


# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(DATASET_PATH)

features = [
    "ph",
    "Turbidity",
    "Solids"
]

target = "Potability"

X = df[features]

y = df[target]


# ==========================================
# 3. SPLIT DATA
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("Jumlah data:")
print("Development:", len(X_train))
print("Testing:", len(X_test))


# ==========================================
# 4. HANDLE MISSING VALUES
# ==========================================

imputer = SimpleImputer(strategy="median")

X_train_imputed = imputer.fit_transform(X_train)

X_test_imputed = imputer.transform(X_test)


# ==========================================
# 5. FUZZY PREDICTION
# ==========================================

from analyzer.fuzzy_engine import predict_water_quality


predictions = []

scores = []

for row in X_test_imputed:

    ph_value = row[0]

    turbidity_value = row[1]

    solids_value = row[2]

    result = predict_water_quality(
        ph_value,
        turbidity_value,
        solids_value
    )

    scores.append(result["score"])

    # Baik = 1
    # Sedang/Buruk = 0

    if result["score"] >= 70:

        predictions.append(1)

    else:

        predictions.append(0)


# ==========================================
# 6. EVALUATION METRICS
# ==========================================

accuracy = accuracy_score(
    y_test,
    predictions
)

precision = precision_score(
    y_test,
    predictions,
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    zero_division=0
)


# ==========================================
# 7. CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(
    y_test,
    predictions,
    labels=[0, 1]
)


# ==========================================
# 8. DISPLAY RESULTS
# ==========================================

print("\n" + "=" * 50)

print("HASIL EVALUASI FUZZY SYSTEM")

print("=" * 50)

print(f"Accuracy  : {accuracy:.4f}")

print(f"Precision : {precision:.4f}")

print(f"Recall    : {recall:.4f}")

print(f"F1-Score  : {f1:.4f}")


print("\nConfusion Matrix:")

print(cm)


print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predictions,
        target_names=[
            "Tidak Potable",
            "Potable"
        ],
        zero_division=0
    )
)


# ==========================================
# 9. SAVE TEST RESULTS
# ==========================================

results = X_test.copy()

results["Actual"] = y_test.values

results["Predicted"] = predictions

results["Fuzzy_Score"] = scores

results["Correct"] = (
    results["Actual"]
    == results["Predicted"]
)


output_path = (
    ROOT_DIR
    / "research"
    / "evaluation_results.csv"
)

results.to_csv(
    output_path,
    index=False
)


print("\nFile evaluasi berhasil disimpan:")

print(output_path)
