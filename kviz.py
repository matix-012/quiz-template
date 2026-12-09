import random

otazky = [
    {
        "otazka": "Co znamená zkratka CPU?",
        "moznosti": {
            "a": "Centrální procesorová jednotka",
            "b": "Paměť počítače",
            "c": "Program pro internet",
        },
        "spravna_odpoved": "a",
        "vysvetleni": "CPU je hlavní součást počítače, která provádí instrukce a výpočty.",
    },
    {
        "otazka": "Jak se nazývá základní jednotka informace?",
        "moznosti": {
            "a": "Metr",
            "b": "Bit",
            "c": "Liter",
        },
        "spravna_odpoved": "b",
        "vysvetleni": "Bit je nejmenší jednotka informace a může nabývat hodnoty 0 nebo 1.",
    },
    {
        "otazka": "Který program slouží k psaní textu?",
        "moznosti": {
            "a": "Textový editor",
            "b": "Kalkulačka",
            "c": "Antivirový program",
        },
        "spravna_odpoved": "a",
        "vysvetleni": "Textový editor slouží k vytváření a úpravám textových dokumentů.",
    },
    {
        "otazka": "Jaké je hlavní město Francie?",
        "moznosti": {
            "a": "Londýn",
            "b": "Paříž",
            "c": "Řím",
        },
        "spravna_odpoved": "b",
        "vysvetleni": "Paříž je hlavní město Francie.",
    },
    {
        "otazka": "Která planeta je známá jako rudá planeta?",
        "moznosti": {
            "a": "Mars",
            "b": "Jupiter",
            "c": "Venuše",
        },
        "spravna_odpoved": "a",
        "vysvetleni": "Mars se díky načervenalému povrchu přezdívá rudá planeta.",
    },
]

print("Vítej v kvízu!")
jmeno = input("Jak se jmenuješ? ")
print("Ahoj, " + jmeno + "! Pojďme začít.\n")

maximalni_skore = len(otazky)

nova_hra = "a"

while nova_hra in ("a", "ano"):
    skore = 0
    spatne_odpovedi = 0
    promichane_otazky = otazky.copy()
    random.shuffle(promichane_otazky)

    # Výpis a vyhodnocení všech otázek
    for cislo_otazky, polozka in enumerate(promichane_otazky, start=1):
        moznosti = [
            (text, pismeno == polozka["spravna_odpoved"])
            for pismeno, text in polozka["moznosti"].items()
        ]
        random.shuffle(moznosti)
        moznosti_podle_pismene = dict(zip(("a", "b", "c"), moznosti))
        spravna = next(
            pismeno
            for pismeno, moznost in moznosti_podle_pismene.items()
            if moznost[1]
        )

        print("Otázka " + str(cislo_otazky) + " ze " + str(maximalni_skore))
        print(polozka["otazka"])
        print("a) " + moznosti_podle_pismene["a"][0])
        print("b) " + moznosti_podle_pismene["b"][0])
        print("c) " + moznosti_podle_pismene["c"][0])

        odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ").strip().lower()
        while odpoved not in ("a", "b", "c"):
            print("Neplatná odpověď. Zadej a, b nebo c.")
            odpoved = input("Zadej písmeno odpovědi (a, b nebo c): ").strip().lower()

        if odpoved == spravna:
            print("Správně!")
            skore = skore + 1
        else:
            print("Špatně!")
            spatne_odpovedi = spatne_odpovedi + 1
            print("Správná odpověď: " + spravna + ") " + moznosti_podle_pismene[spravna][0])

        print("Vysvětlení: " + polozka["vysvetleni"])
        print("Aktuální počet bodů: " + str(skore))
        print()

    if skore == maximalni_skore:
        print("Výborně!")
    elif skore >= maximalni_skore / 2:
        print("Dobrá práce.")
    else:
        print("Zkus to znovu")

    print(jmeno + ", získal/a jsi " + str(skore) + " ze " + str(maximalni_skore) + " bodů.")
    print("Počet špatných odpovědí: " + str(spatne_odpovedi))
    uspesnost = round(skore / maximalni_skore * 100, 1)
    print("Správně jsi zodpověděl/a " + str(uspesnost) + " % otázek.")
    nova_hra = input("Chceš novou hru? (a/n): ").lower()