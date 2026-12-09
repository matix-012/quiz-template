kladnych = 0

for cislo in range(5):
    zadane_cislo = int(input("Zadej celé číslo: "))

    if zadane_cislo > 0:
        kladnych = kladnych + 1

print("Počet kladných čísel: " + str(kladnych))