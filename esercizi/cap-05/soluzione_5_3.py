# Soluzione 5.3: il listino dei prezzi, in colonne
from decimal import Decimal


def euro(importo):
    """Scrive un importo all'italiana,
    con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def riga(voce, importo):
    """Una riga di scontrino: la voce
    a sinistra, l'importo a destra."""
    return f"{voce:<26}{euro(importo):>8}"


catalogo = {
    "9788800000017": {
        "titolo": "I promessi sposi",
        "prezzo": Decimal("12.50"),
    },
    "9788800000024": {
        "titolo": "Il fu Mattia Pascal",
        "prezzo": Decimal("9.90"),
    },
    "9788800000048": {
        "titolo": "Le avventure di Pinocchio",
        "prezzo": Decimal("8.90"),
    },
}

print("Listino Capoverso")
print("-" * 34)
for scheda in catalogo.values():
    print(riga(scheda["titolo"], scheda["prezzo"]))
