import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt


# ==========================================
# 1. UNIVERSE / RENTANG NILAI
# ==========================================

ph = np.arange(0, 14.01, 0.01)

turbidity = np.arange(0, 7.01, 0.01)

solids = np.arange(0, 65001, 10)

quality = np.arange(0, 101, 1)


# ==========================================
# 2. MEMBERSHIP FUNCTION pH
# ==========================================

ph_acid = fuzz.trapmf(
    ph,
    [0, 0, 6, 6.5]
)

ph_normal = fuzz.trapmf(
    ph,
    [6.5, 7, 8, 8.5]
)

ph_alkaline = fuzz.trapmf(
    ph,
    [8.5, 9, 14, 14]
)


# ==========================================
# 3. MEMBERSHIP FUNCTION TURBIDITY
# ==========================================

turbidity_clear = fuzz.trapmf(
    turbidity,
    [0, 0, 3, 3.5]
)

turbidity_medium = fuzz.trimf(
    turbidity,
    [3, 4, 5]
)

turbidity_cloudy = fuzz.trapmf(
    turbidity,
    [4.5, 5.5, 7, 7]
)


# ==========================================
# 4. MEMBERSHIP FUNCTION SOLIDS
# ==========================================

solids_low = fuzz.trapmf(
    solids,
    [0, 0, 15000, 20000]
)

solids_medium = fuzz.trimf(
    solids,
    [15000, 22000, 30000]
)

solids_high = fuzz.trapmf(
    solids,
    [25000, 35000, 65000, 65000]
)


# ==========================================
# 5. MEMBERSHIP FUNCTION OUTPUT
# ==========================================

quality_bad = fuzz.trapmf(
    quality,
    [0, 0, 25, 45]
)

quality_medium = fuzz.trimf(
    quality,
    [25, 50, 75]
)

quality_good = fuzz.trapmf(
    quality,
    [55, 75, 100, 100]
)


# ==========================================
# 6. MEMBUAT GRAFIK
# ==========================================

fig, axes = plt.subplots(
    2,
    2,
    figsize=(14, 10)
)


# ==========================================
# GRAFIK pH
# ==========================================

axes[0, 0].plot(
    ph,
    ph_acid,
    label="Asam"
)

axes[0, 0].plot(
    ph,
    ph_normal,
    label="Normal"
)

axes[0, 0].plot(
    ph,
    ph_alkaline,
    label="Basa"
)

axes[0, 0].set_title("Membership Function pH")

axes[0, 0].set_xlabel("pH")

axes[0, 0].set_ylabel("Membership Degree")

axes[0, 0].legend()

axes[0, 0].grid()


# ==========================================
# GRAFIK TURBIDITY
# ==========================================

axes[0, 1].plot(
    turbidity,
    turbidity_clear,
    label="Jernih"
)

axes[0, 1].plot(
    turbidity,
    turbidity_medium,
    label="Sedang"
)

axes[0, 1].plot(
    turbidity,
    turbidity_cloudy,
    label="Keruh"
)

axes[0, 1].set_title("Membership Function Turbidity")

axes[0, 1].set_xlabel("Turbidity")

axes[0, 1].set_ylabel("Membership Degree")

axes[0, 1].legend()

axes[0, 1].grid()


# ==========================================
# GRAFIK SOLIDS
# ==========================================

axes[1, 0].plot(
    solids,
    solids_low,
    label="Rendah"
)

axes[1, 0].plot(
    solids,
    solids_medium,
    label="Sedang"
)

axes[1, 0].plot(
    solids,
    solids_high,
    label="Tinggi"
)

axes[1, 0].set_title("Membership Function Solids")

axes[1, 0].set_xlabel("Solids")

axes[1, 0].set_ylabel("Membership Degree")

axes[1, 0].legend()

axes[1, 0].grid()


# ==========================================
# GRAFIK OUTPUT
# ==========================================

axes[1, 1].plot(
    quality,
    quality_bad,
    label="Buruk"
)

axes[1, 1].plot(
    quality,
    quality_medium,
    label="Sedang"
)

axes[1, 1].plot(
    quality,
    quality_good,
    label="Baik"
)

axes[1, 1].set_title("Membership Function Water Quality Score")

axes[1, 1].set_xlabel("Score")

axes[1, 1].set_ylabel("Membership Degree")

axes[1, 1].legend()

axes[1, 1].grid()


# ==========================================
# 7. MENAMPILKAN SEMUA GRAFIK
# ==========================================

plt.tight_layout()

plt.show()
