# Soluzione 4.4: il listino dei prezzi, stampato da una funzione
from decimal import Decimal


def separatore(lunghezza):
    print("-" * lunghezza)


def stampa_listino(catalogo):
    """Stampa titolo e prezzo di ogni libro
    del catalogo, tra due separatori."""
    separatore(32)
    for scheda in catalogo.values():
        print(f"{scheda['titolo']}: {scheda['prezzo']} euro")
    separatore(32)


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
stampa_listino(catalogo)
