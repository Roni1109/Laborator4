import json
import os

DATE_IMPLICITE = [
    {"nume": "Andrei Popescu", "punctaj": 95, "timp": 118},
    {"nume": "Maria Ionescu",  "punctaj": 95, "timp": 115},
    {"nume": "Vlad Dumitru",   "punctaj": 88, "timp": 120},
    {"nume": "Ana Matei",      "punctaj": 100, "timp": 110},
    {"nume": "Anca Pavel",     "punctaj": 100, "timp": 110},
]
FISIER = "competitori.json"


def incarca_date():
    if not os.path.exists(FISIER):
        with open(FISIER, "w", encoding="utf-8") as f:
            json.dump(DATE_IMPLICITE, f, indent=4, ensure_ascii=False)
        return DATE_IMPLICITE
    try:
        with open(FISIER, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Eroare la citire: {e}")
        return []


def salveaza(competitori):
    with open(FISIER, "w", encoding="utf-8") as f:
        json.dump(competitori, f, indent=4, ensure_ascii=False)
    print("💾 Salvat.")


def citeste_text(mesaj):
    while not (v := input(mesaj).strip()):
        print("❌ Câmpul nu poate fi gol.")
    return v


def citeste_int(mesaj):
    while True:
        try:
            v = int(input(mesaj))
            if v >= 0:
                return v
            print("❌ Număr pozitiv.")
        except ValueError:
            print("❌ Număr întreg valid.")


# Cheie de sortare: punctaj descrescător, timp crescător, nume alfabetic
def cheie(c):
    return (-c["punctaj"], c["timp"], c["nume"].lower())


def quicksort(lst):
    if len(lst) <= 1:
        return lst
    pivot = cheie(lst[len(lst) // 2])
    st  = [x for x in lst if cheie(x) <  pivot]
    mij = [x for x in lst if cheie(x) == pivot]
    dr  = [x for x in lst if cheie(x) >  pivot]
    return quicksort(st) + mij + quicksort(dr)


def afiseaza_lista(competitori):
    print("\n--- COMPETITORI (nesortați) ---")
    if not competitori:
        print("⚠️ Lista e goală.")
        return
    print(f"{'Nume':<25} {'Punctaj':<10} {'Timp (s)'}")
    print("-" * 45)
    for c in competitori:
        print(f"{c['nume']:<25} {c['punctaj']:<10} {c['timp']}")


def adauga(competitori):
    print("\n--- Adăugare competitor ---")
    c = {"nume": citeste_text("Nume: "), "punctaj": citeste_int("Punctaj: "), "timp": citeste_int("Timp (s): ")}
    competitori.append(c)
    print(f"✅ '{c['nume']}' adăugat.")
    salveaza(competitori)


def actualizeaza(competitori):
    print("\n--- Actualizare competitor ---")
    if not competitori:
        print("⚠️ Lista e goală.")
        return
    cauta = citeste_text("Numele exact: ").lower()
    for c in competitori:
        if c["nume"].lower() == cauta:
            c["punctaj"] = citeste_int("Punctaj nou: ")
            c["timp"]    = citeste_int("Timp nou (s): ")
            print(f"✅ '{c['nume']}' actualizat.")
            salveaza(competitori)
            return
    print("❌ Competitorul nu există.")


def afiseaza_clasament(competitori):
    print("\n" + "=" * 52)
    print("              CLASAMENT FINAL")
    print("=" * 52)
    if not competitori:
        print("⚠️ Nu există date.")
        return
    sortat = quicksort(competitori)
    print(f"{'Loc':<5} {'Nume':<25} {'Punctaj':<9} {'Timp'}")
    print("-" * 52)
    loc = 1
    for i, c in enumerate(sortat):
        if i > 0 and cheie(c) != cheie(sortat[i - 1]):
            loc = i + 1
        print(f"{loc:<5} {c['nume']:<25} {c['punctaj']:<9} {c['timp']}")
    print("=" * 52)


def statistici(competitori):
    print("\n--- STATISTICI ---")
    if not competitori:
        print("⚠️ Nu există date.")
        return
    pct = [c["punctaj"] for c in competitori]
    print(f"Total competitori : {len(competitori)}")
    print(f"Punctaj maxim     : {max(pct)}")
    print(f"Punctaj minim     : {min(pct)}")
    print(f"Media punctajelor : {sum(pct)/len(pct):.2f}")
    print(f"Cel mai bun timp  : {min(c['timp'] for c in competitori)} s")


def main():
    competitori = incarca_date()
    meniu = {
        "1": ("Afișare listă", afiseaza_lista),
        "2": ("Adăugare competitor", adauga),
        "3": ("Actualizare competitor", actualizeaza),
        "4": ("Clasament final", afiseaza_clasament),
        "5": ("Statistici", statistici),
    }
    while True:
        print("\n=== RANKING COMPETIȚII ===")
        for k, (label, _) in meniu.items():
            print(f"  {k}. {label}")
        print("  0. Ieșire")
        opt = input("Opțiune: ").strip()
        if opt == "0":
            print("La revedere!")
            break
        elif opt in meniu:
            func = meniu[opt][1]
            # funcțiile cu listă primesc lista; cele fără — nu
            func(competitori)
        else:
            print("❌ Opțiune invalidă.")


if __name__ == "__main__":
    main()
