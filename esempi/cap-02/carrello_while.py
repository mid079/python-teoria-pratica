# Il carrello: si aggiungono prezzi finché non si scrive "fine"
from decimal import Decimal

totale = Decimal("0")
numero_libri = 0

testo = input("Prezzo (fine per chiudere): ")
while testo != "fine":
    prezzo = Decimal(testo.replace(",", "."))
    totale = totale + prezzo
    numero_libri = numero_libri + 1
    # la domanda si ripete
    testo = input("Prezzo (fine per chiudere): ")

print(f"{numero_libri} libri, totale {totale} euro")
