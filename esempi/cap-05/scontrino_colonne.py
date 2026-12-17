# Le righe dello scontrino in colonne, con gli importi all'italiana
from decimal import Decimal


def euro(importo):
    """Scrive un importo all'italiana,
    con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def riga(voce, importo):
    """Una riga di scontrino: la voce
    a sinistra, l'importo a destra."""
    return f"{voce:<26}{euro(importo):>8}"


print(riga("I promessi sposi", Decimal("12.50")))
print(riga("Le avventure di Pinocchio", Decimal("8.90")))
print(riga("Totale", Decimal("21.40")))
