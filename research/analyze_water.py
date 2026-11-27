import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. MEMBACA DATASET
# ==========================================

df = pd.read_csv("dataset/water_potability.csv")

# Parameter yang akan digunakan dalam sistem fuzzy
features = ["ph", "Turbidity", "Solids"]

data = df[features]


# ==========================================
# 2. STATISTIK PARAMETER
# ==========================================

print("=== STATISTIK PARAMETER FUZZY ===")

print(data.describe())


# ==========================================
# 3. MISSING VALUES
# ==========================================

print("\n=== MISSING VALUES ===")

print(data.isnull().sum())


# ==========================================
# 4. PERCENTILE
# ==========================================

print("\n=== PERCENTILE ===")

for feature in features:

    print(f"\nParameter: {feature}")

    print(data[feature].quantile([
        0.05,
        0.10,
        0.25,
        0.50,
        0.75,
        0.90,
        0.95
    ]))


# ==========================================
# 5. HISTOGRAM
# ==========================================

for feature in features:

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data[feature].dropna(),
        kde=True
    )

    plt.title(f"Distribusi {feature}")

    plt.xlabel(feature)

    plt.ylabel("Frekuensi")

    plt.tight_layout()

    plt.show()


# ==========================================
# 6. BOX PLOT
# ==========================================

for feature in features:

    plt.figure(figsize=(8, 4))

    sns.boxplot(x=data[feature])

    plt.title(f"Boxplot {feature}")

    plt.tight_layout()

    plt.show()


# ==========================================
# 7. KORELASI
# ==========================================

plt.figure(figsize=(8, 6))

sns.heatmap(
    df[features + ["Potability"]].corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Matrix")

plt.tight_layout()

plt.show()
