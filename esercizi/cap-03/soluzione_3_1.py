# Soluzione 3.1: il valore del magazzino
from decimal import Decimal

catalogo = {
    "9788800000017": {
        "titolo": "I promessi sposi",
        "prezzo": Decimal("12.50"),
        "copie": 3,
    },
    "9788800000024": {
        "titolo": "Il fu Mattia Pascal",
        "prezzo": Decimal("9.90"),
        "copie": 2,
    },
    "9788800000031": {
        "titolo": "I Malavoglia",
        "prezzo": Decimal("10.50"),
        "copie": 0,
    },
}

valore = Decimal("0.00")
# values(): solo le schede, senza gli ISBN
for scheda in catalogo.values():
    valore += scheda["prezzo"] * scheda["copie"]
print(f"Valore del magazzino: {valore} euro")
