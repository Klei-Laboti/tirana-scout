# Tirana Apartment Scout - versioni 2

apartments = [
    {"zona": "Bllok",          "cmimi": 120000, "dhoma": 2, "m2": 65},
    {"zona": "Ali Demi",       "cmimi": 78000,  "dhoma": 2, "m2": 60},
    {"zona": "Astir",          "cmimi": 65000,  "dhoma": 1, "m2": 48},
    {"zona": "Komuna Parisit", "cmimi": 135000, "dhoma": 3, "m2": 90},
    {"zona": "Yzberisht",      "cmimi": 52000,  "dhoma": 1, "m2": 45},
]

# 1. Llogarit cmimin per m2 per cdo apartament
for a in apartments:
    a["cmimi_m2"] = a["cmimi"] / a["m2"]

# 2. Gjej mesataren e cmimit per m2
mesatare = sum(a["cmimi_m2"] for a in apartments) / len(apartments)

# 3. Vendos nje etikete sipas krahasimit me mesataren
def vlereso(cmimi_m2, mesatare):
    if cmimi_m2 < mesatare * 0.9:
        return "OFERTE E MIRE"
    elif cmimi_m2 > mesatare * 1.1:
        return "I SHTRENJTE"
    else:
        return "NORMAL"

print("=== Vleresimi i apartamenteve ne Tirane ===")
print(f"Cmimi mesatar per m2: {mesatare:.0f} EUR\n")

for a in apartments:
    etiketa = vlereso(a["cmimi_m2"], mesatare)
    print(f"{a['zona']:16} | {a['m2']} m2 | {a['cmimi_m2']:.0f} EUR/m2 | {etiketa}")