# try ed except: provare, e se va
# storto rimediare invece di fermarsi
from decimal import Decimal, InvalidOperation


def chiedi_prezzo():
    """Chiede un prezzo finché non ne viene scritto uno valido."""
    while True:
        testo = input("Prezzo: ")
        try:
            return Decimal(testo.replace(",", "."))
        except InvalidOperation:
            print(
                "Questo non è un prezzo: riprova, per esempio 12,50"
            )


prezzo = chiedi_prezzo()
print(f"Prezzo registrato: {prezzo}")
