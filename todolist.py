# Lista de sarcini: adauga, bifeaza, sterge. Se salveaza in sarcini.txt
from pathlib import Path

FISIER = Path(__file__).resolve().parent / "sarcini.txt"

sarcini = []
if FISIER.exists():
    sarcini = FISIER.read_text(encoding="utf-8").splitlines()

def salveaza():
    FISIER.write_text("\n".join(sarcini), encoding="utf-8")

def alege_numar():
    raspuns = input("Numarul sarcinii: ")
    if raspuns.isdecimal() and 1 <= int(raspuns) <= len(sarcini):
        return int(raspuns) - 1  # in lista pozitiile incep de la 0
    print("Numar gresit.")
    return None

while True:
    print("\n--- Sarcinile tale ---")
    if not sarcini:
        print("(nimic de facut)")
    for i, sarcina in enumerate(sarcini, 1):
        print(i, sarcina)

    optiune = input("\n1 adauga | 2 bifeaza | 3 sterge | 4 iesire: ")

    if optiune == "1":
        noua = input("Ce ai de facut? ").strip()
        if noua:
            sarcini.append("[ ] " + noua)
    elif optiune == "2":
        i = alege_numar()
        if i is not None:
            sarcini[i] = sarcini[i].replace("[ ]", "[x]", 1)
    elif optiune == "3":
        i = alege_numar()
        if i is not None:
            sarcini.pop(i)
    elif optiune == "4":
        break
    else:
        print("Alege 1, 2, 3 sau 4.")
    salveaza()
