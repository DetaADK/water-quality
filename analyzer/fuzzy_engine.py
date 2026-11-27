
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


# ==========================================
# 1. UNIVERSE OF DISCOURSE
# ==========================================

ph_range = np.arange(0, 14.01, 0.01)

turbidity_range = np.arange(0, 7.01, 0.01)

solids_range = np.arange(0, 65001, 10)  

quality_range = np.arange(0, 101, 1)


# ==========================================
# 2. FUZZY VARIABLES
# ==========================================

ph = ctrl.Antecedent(ph_range, "ph")

turbidity = ctrl.Antecedent(
    turbidity_range, "turbidity"
)

solids = ctrl.Antecedent(
    solids_range, "solids"
)

quality = ctrl.Consequent(
    quality_range, "quality"
)


# ==========================================
# 3. MEMBERSHIP FUNCTION pH
# ==========================================

ph["asam"] = fuzz.trapmf(
    ph.universe, [0, 0, 6, 6.8]
)

ph["normal"] = fuzz.trapmf(
    ph.universe, [6.3, 6.8, 8, 8.5]
)

ph["basa"] = fuzz.trapmf(
    ph.universe, [8, 8.5, 14, 14]
)


# ==========================================
# 4. MEMBERSHIP FUNCTION TURBIDITY
# ==========================================

turbidity["jernih"] = fuzz.trapmf(
    turbidity.universe, [0, 0, 3, 3.5]
)

turbidity["sedang"] = fuzz.trimf(
    turbidity.universe, [3, 4, 5]
)

turbidity["keruh"] = fuzz.trapmf(
    turbidity.universe, [4.5, 5.5, 7, 7]
)


# ==========================================
# 5. MEMBERSHIP FUNCTION SOLIDS
# ==========================================

solids["rendah"] = fuzz.trapmf(
    solids.universe, [0, 0, 15000, 20000]
)

solids["sedang"] = fuzz.trimf(
    solids.universe, [15000, 22000, 30000]
)

solids["tinggi"] = fuzz.trapmf(
    solids.universe, [25000, 35000, 65000, 65000]
)


# ==========================================
# 6. MEMBERSHIP FUNCTION OUTPUT
# ==========================================

quality["buruk"] = fuzz.trapmf(
    quality.universe, [0, 0, 25, 45]
)

quality["sedang"] = fuzz.trimf(
    quality.universe, [25, 50, 75]
)

quality["baik"] = fuzz.trapmf(
    quality.universe, [55, 75, 100, 100]
)


# ==========================================
# 7. RULE BASE
# ==========================================

ph_categories = ["asam", "normal", "basa"]

turbidity_categories = [
    "jernih", "sedang", "keruh"
]

solids_categories = [
    "rendah", "sedang", "tinggi"
]


severity = {
    "asam": 2,
    "normal": 0,
    "basa": 2,

    "jernih": 0,
    "sedang": 1,
    "keruh": 2,

    "rendah": 0,
    "tinggi": 2
}


def determine_output(total_severity):

    if total_severity <= 1:
        return "baik"

    elif total_severity <= 3:
        return "sedang"

    else:
        return "buruk"


rules = []

for ph_category in ph_categories:

    for turbidity_category in turbidity_categories:

        for solids_category in solids_categories:

            total_severity = (
                severity[ph_category]
                + severity[turbidity_category]
                + severity[solids_category]
            )

            output_category = determine_output(
                total_severity
            )

            rule = ctrl.Rule(
                ph[ph_category]
                & turbidity[turbidity_category]
                & solids[solids_category],

                quality[output_category]
            )

            rules.append(rule)


# ==========================================
# 8. FUZZY CONTROL SYSTEM
# ==========================================

fuzzy_system = ctrl.ControlSystem(rules)


# ==========================================
# 9. PREDICTION FUNCTION
# ==========================================

def predict_water_quality(
    ph_value,
    turbidity_value,
    solids_value
):

    simulation = ctrl.ControlSystemSimulation(
        fuzzy_system
    )

    simulation.input["ph"] = ph_value

    simulation.input["turbidity"] = turbidity_value

    simulation.input["solids"] = solids_value

    simulation.compute()

    score = simulation.output["quality"]

    if score < 40:
        category = "Buruk"

    elif score < 70:
        category = "Sedang"

    else:
        category = "Baik"

    return {
        "score": round(float(score), 2),
        "category": category
    }


# ==========================================
# 10. TESTING
# ==========================================

if __name__ == "__main__":

    test_cases = [
        {
            "name": "Kasus A",
            "ph": 7.2,
            "turbidity": 3.2,
            "solids": 12000
        },

        {
            "name": "Kasus B",
            "ph": 7.2,
            "turbidity": 5.8,
            "solids": 40000
        },

        {
            "name": "Kasus C",
            "ph": 5.5,
            "turbidity": 5.8,
            "solids": 40000
        }
    ]

    print("FUZZY WATER QUALITY SYSTEM")
    print(f"Total rules: {len(rules)}")

    for case in test_cases:

        result = predict_water_quality(
            case["ph"],
            case["turbidity"],
            case["solids"]
        )

        print("\n" + "=" * 40)

        print(case["name"])

        print(f"pH: {case['ph']}")

        print(
            f"Turbidity: {case['turbidity']}"
        )

        print(f"Solids: {case['solids']}")

        print(f"Score: {result['score']}")

        print(
            f"Category: {result['category']}"
        )
