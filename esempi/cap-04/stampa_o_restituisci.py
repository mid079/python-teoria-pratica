# Attenzione: stampare un valore non vuol dire restituirlo
from decimal import Decimal


def prezzo_stampato(testo):
    print(Decimal(testo.replace(",", ".")))   # lo stampa, ma non lo restituisce


risultato = prezzo_stampato("16,90")
print("Risultato:", risultato)
