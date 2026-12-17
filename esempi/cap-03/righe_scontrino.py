# Una lista di tuple: ogni riga dello scontrino è una coppia (titolo, prezzo)
from decimal import Decimal

carrello = [
    ("I promessi sposi", Decimal("12.50")),
    ("Le avventure di Pinocchio", Decimal("8.90")),
]
carrello.append(("La coscienza di Zeno", Decimal("13.00")))

totale = Decimal("0.00")
for titolo, prezzo in carrello:      # ogni coppia si spacchetta in due variabili
    print(f"{titolo}: {prezzo} euro")
    totale += prezzo
print(f"Totale: {totale} euro")
