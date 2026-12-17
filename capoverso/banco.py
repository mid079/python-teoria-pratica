# banco.py: il banco di Capoverso, con il catalogo e il carrello
from decimal import Decimal, ROUND_HALF_UP

# Il catalogo: per ogni ISBN, la scheda del libro (codici inventati ma validi)
catalogo = {
    "9788800000017": {"titolo": "I promessi sposi", "autore": "Alessandro Manzoni",
                      "prezzo": Decimal("12.50"), "copie": 3},
    "9788800000024": {"titolo": "Il fu Mattia Pascal", "autore": "Luigi Pirandello",
                      "prezzo": Decimal("9.90"), "copie": 2},
    "9788800000031": {"titolo": "I Malavoglia", "autore": "Giovanni Verga",
                      "prezzo": Decimal("10.50"), "copie": 0},
    "9788800000048": {"titolo": "Le avventure di Pinocchio", "autore": "Carlo Collodi",
                      "prezzo": Decimal("8.90"), "copie": 5},
    "9788800000055": {"titolo": "La coscienza di Zeno", "autore": "Italo Svevo",
                      "prezzo": Decimal("13.00"), "copie": 1},
}

carrello = []   # le righe dello scontrino: coppie (titolo, prezzo)

print("Capoverso - cassa")
print("Scrivi gli ISBN uno alla volta, poi fine per chiudere.")

# Il carrello: si riempie finché non si scrive "fine"
while True:
    isbn = input("ISBN: ")
    if isbn == "fine":
        break
    if isbn == "":
        continue
    if isbn not in catalogo:
        print("Questo ISBN non è nel catalogo")
        continue
    libro = catalogo[isbn]                   # la scheda del libro
    if libro["copie"] == 0:
        print(f"{libro['titolo']}: esaurito")
        continue
    libro["copie"] -= 1                      # una copia in meno in negozio
    carrello.append((libro["titolo"], libro["prezzo"]))
    print(f"Aggiunto: {libro['titolo']}, {libro['prezzo']} euro")

if len(carrello) == 0:
    print("Carrello vuoto: nessuno scontrino")
else:
    totale = Decimal("0.00")
    for titolo, prezzo in carrello:
        totale += prezzo

    tessera = input("Il cliente ha la tessera? (s/n) ")
    sconto = Decimal("0.00")
    if tessera == "s":
        # 5% di sconto, arrotondato al centesimo come alla cassa
        sconto = (totale * Decimal("0.05")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    da_pagare = totale - sconto

    # Lo scontrino: prima le righe dei libri, poi i totali
    print("-" * 32)
    for titolo, prezzo in carrello:
        print(f"{titolo}: {prezzo} euro")
    print("-" * 32)
    print(f"Libri: {len(carrello)}")
    print(f"Totale: {totale} euro")
    if sconto > 0:
        print(f"Sconto tessera: {sconto} euro")
    print(f"Da pagare: {da_pagare} euro")
    print("-" * 32)
