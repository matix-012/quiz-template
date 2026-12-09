otazky = [
    {
        "otazka": "Co znamená zkratka CPU?",
        "moznosti": {
            "a": "Centrální procesorová jednotka",
            "b": "Paměť počítače",
            "c": "Program pro internet",
        },
        "spravna_odpoved": "a",
    },
    {
        "otazka": "Jak se nazývá základní jednotka informace?",
        "moznosti": {
            "a": "Metr",
            "b": "Bit",
            "c": "Liter",
        },
        "spravna_odpoved": "b",
    },
    {
        "otazka": "Který program slouží k psaní textu?",
        "moznosti": {
            "a": "Textový editor",
            "b": "Kalkulačka",
            "c": "Antivirový program",
        },
        "spravna_odpoved": "a",
    },
        {
        "otazka": "Jaký je hlavní město Francie?",
        "moznosti": {
            "a": "Londýn",
            "b": "Paříž",
            "c": "Řím",
        },
        "spravna_odpoved": "b",
    },
]

skore = 0
maximalni_skore = len(otazky)

# Výpis a vyhodnocení všech otázek
for polozka in otazky:
    print(polozka["otazka"])
    print("a) " + polozka["moznosti"]["a"])
    print("b) " + polozka["moznosti"]["b"])
    print("c) " + polozka["moznosti"]["c"])

    odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ").lower()

    if odpoved == polozka["spravna_odpoved"]:
        print("Správně!")
        skore = skore + 1
    else:
        print("Špatně!")

    print()

if skore == maximalni_skore:
    print("Výborně!")
elif skore >= maximalni_skore / 2:
    print("Dobrá práce.")
else:
    print("Zkus to znovu")

print("Získal/a jsi " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")