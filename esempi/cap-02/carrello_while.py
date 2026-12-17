# Il carrello: si aggiungono prezzi finché non si scrive "fine"
from decimal import Decimal

totale = Decimal("0")
numero_libri = 0

testo = input("Prezzo (fine per chiudere): ")
while testo != "fine":
    prezzo = Decimal(testo.replace(",", "."))
    totale = totale + prezzo
    numero_libri = numero_libri + 1
    testo = input("Prezzo (fine per chiudere): ")   # la domanda si ripete

print(f"{numero_libri} libri, totale {totale} euro")
