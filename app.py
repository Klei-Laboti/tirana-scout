# Tirana Apartment Scout - versioni 1

apartments = [
    {"zona": "Bllok",          "cmimi": 120000, "dhoma": 2, "m2": 65},
    {"zona": "Ali Demi",       "cmimi": 78000,  "dhoma": 2, "m2": 60},
    {"zona": "Astir",          "cmimi": 65000,  "dhoma": 1, "m2": 48},
    {"zona": "Komuna Parisit", "cmimi": 135000, "dhoma": 3, "m2": 90},
    {"zona": "Yzberisht",      "cmimi": 52000,  "dhoma": 1, "m2": 45},
]

print("=== Apartamentet ne Tirane ===")
for a in apartments:
    print(f"{a['zona']:16} | {a['dhoma']} dhoma | {a['m2']} m2 | {a['cmimi']} EUR")