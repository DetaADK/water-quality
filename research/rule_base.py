# Kategori fuzzy untuk setiap input

ph_categories = ["Asam", "Normal", "Basa"]

turbidity_categories = ["Jernih", "Sedang", "Keruh"]

solids_categories = ["Rendah", "Sedang", "Tinggi"]


# Tingkat severity setiap kategori

severity = {
    "Asam": 2,
    "Normal": 0,
    "Basa": 2,

    "Jernih": 0,
    "Sedang": 1,
    "Keruh": 2,

    "Rendah": 0,
    "Tinggi": 2,
}


# Fungsi menentukan output

def determine_output(total_severity):

    if total_severity <= 1:
        return "Baik"

    elif total_severity <= 3:
        return "Sedang"

    else:
        return "Buruk"


# Generate seluruh kombinasi aturan

rules = []

for ph in ph_categories:

    for turbidity in turbidity_categories:

        for solids in solids_categories:

            total_severity = (
                severity[ph]
                + severity[turbidity]
                + severity[solids]
            )

            output = determine_output(total_severity)

            rule = {
                "ph": ph,
                "turbidity": turbidity,
                "solids": solids,
                "severity": total_severity,
                "output": output
            }

            rules.append(rule)


# Menampilkan seluruh aturan

for index, rule in enumerate(rules, start=1):

    print(f"Rule {index}")

    print(
        f"IF pH {rule['ph']} "
        f"AND Turbidity {rule['turbidity']} "
        f"AND Solids {rule['solids']} "
        f"THEN Kualitas {rule['output']}"
    )

    print("-" * 60)


print(f"Total aturan: {len(rules)}")