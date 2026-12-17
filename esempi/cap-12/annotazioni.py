# Le annotazioni di tipo dicono che cosa entra in una funzione e che cosa ne esce
from decimal import Decimal


def euro(importo: Decimal) -> str:
    """Scrive un importo all'italiana, con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


print(euro(Decimal("9.5")))
print(euro("9.5"))          # sbagliato: un testo al posto di un Decimal
