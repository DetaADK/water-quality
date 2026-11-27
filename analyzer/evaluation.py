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

from .fuzzy_engine import predict_water_quality


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "dataset" / "water_potability.csv"

FEATURES = [
    "ph",
    "Turbidity",
    "Solids"
]

TARGET = "Potability"


# ==========================================
# 2. MAIN EVALUATION FUNCTION
# ==========================================

def evaluate_dataset():

    # --------------------------------------
    # Load dataset
    # --------------------------------------

    df = pd.read_csv(DATASET_PATH)

    X = df[FEATURES]

    y = df[TARGET]


    # --------------------------------------
    # Split dataset
    # --------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )


    # --------------------------------------
    # Handle missing values
    # --------------------------------------

    imputer = SimpleImputer(strategy="median")

    X_train_imputed = imputer.fit_transform(X_train)

    X_test_imputed = imputer.transform(X_test)


    # --------------------------------------
    # Fuzzy prediction
    # --------------------------------------

    predictions = []

    scores = []

    categories = []


    for row in X_test_imputed:

        ph_value = row[0]

        turbidity_value = row[1]

        solids_value = row[2]


        result = predict_water_quality(
            ph_value,
            turbidity_value,
            solids_value
        )


        score = result["score"]

        category = result["category"]


        scores.append(score)

        categories.append(category)


        # ----------------------------------
        # Convert fuzzy score to binary
        # ----------------------------------

        if score >= 70:

            predictions.append(1)

        else:

            predictions.append(0)


    # ======================================
    # 3. EVALUATION METRICS
    # ======================================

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


    # ======================================
    # 4. CONFUSION MATRIX
    # ======================================

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=[0, 1]
    )


    # ======================================
    # 5. CLASSIFICATION REPORT
    # ======================================

    report = classification_report(
        y_test,
        predictions,
        target_names=[
            "Not Potable",
            "Potable"
        ],
        zero_division=0,
        output_dict=True
    )


    # ======================================
    # 6. RESULT TABLE
    # ======================================

    results = X_test.copy()

    results["Actual"] = y_test.values

    results["Predicted"] = predictions

    results["Fuzzy_Score"] = scores

    results["Fuzzy_Category"] = categories

    results["Correct"] = (
        results["Actual"]
        == results["Predicted"]
    )


    # Reset index for table display

    results = results.reset_index(drop=True)


    # ======================================
    # 7. RETURN EVALUATION RESULTS
    # ======================================

    return {

        "total_data": len(df),

        "development_data": len(X_train),

        "testing_data": len(X_test),

        "accuracy": accuracy,

        "precision": precision,

        "recall": recall,

        "f1_score": f1,

        "confusion_matrix": cm.tolist(),

        "classification_report": report,

        "results": results

    }