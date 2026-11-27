import sys
from pathlib import Path

import matplotlib.pyplot as plt


# ==========================================
# 1. PROJECT PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT_DIR))

OUTPUT_DIR = ROOT_DIR / "docs" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. IMPORT FUZZY VARIABLES
# ==========================================

from analyzer.fuzzy_engine import (
    ph,
    turbidity,
    solids,
    quality
)


# ==========================================
# 3. FUNCTION TO PLOT MEMBERSHIP
# ==========================================

def plot_membership(variable, title, xlabel, filename):

    plt.figure(figsize=(9, 5))

    for label, membership in variable.terms.items():

        plt.plot(
            variable.universe,
            membership.mf,
            label=label
        )

    plt.title(title)

    plt.xlabel(xlabel)

    plt.ylabel("Membership Degree")

    plt.ylim(0, 1.05)

    plt.legend()

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    output_path = OUTPUT_DIR / filename

    plt.savefig(
        output_path,
        dpi=300
    )

    plt.show()

    print(f"Saved: {output_path}")


# ==========================================
# 4. PLOT ALL MEMBERSHIP FUNCTIONS
# ==========================================

plot_membership(
    ph,
    "Membership Function - pH",
    "pH Value",
    "membership_ph.png"
)

plot_membership(
    turbidity,
    "Membership Function - Turbidity",
    "Turbidity",
    "membership_turbidity.png"
)

plot_membership(
    solids,
    "Membership Function - Solids",
    "Solids Value",
    "membership_solids.png"
)

plot_membership(
    quality,
    "Membership Function - Water Quality",
    "Water Quality Score",
    "membership_quality.png"
)