# Due except: ogni tipo di eccezione ha la sua risposta
from decimal import Decimal, InvalidOperation

righe = [
    {"titolo": "Cuore", "prezzo": "9.50", "copie": "4"},
    # una O al posto dello zero
    {"titolo": "Myricae", "prezzo": "7,5O", "copie": "3"},
    {"titolo": "Il piacere", "prezzo": "11.00", "copie": "due"},
]

for dati in righe:
    try:
        prezzo = Decimal(dati["prezzo"].replace(",", "."))
        copie = int(dati["copie"])
        print(f"{dati['titolo']}: {prezzo} euro, {copie} copie")
    except InvalidOperation:
        print(f"{dati['titolo']}: il prezzo non è valido")
    except ValueError:
        print(f"{dati['titolo']}: le copie non sono un numero")
