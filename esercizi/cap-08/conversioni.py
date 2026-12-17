# conversioni.py (soluzione 8.1): le
# conversioni fra testo e prezzi, in un modulo
from decimal import Decimal


def prezzo_da_testo(testo):
    """Trasforma un prezzo scritto a mano, con
    la virgola o con il punto, in un Decimal."""
    return Decimal(testo.strip().replace(",", "."))


def euro(importo):
    """Scrive un importo all'italiana,
    con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")
