# Attenzione: stampare un valore non vuol dire restituirlo
from decimal import Decimal


def prezzo_stampato(testo):
    # lo stampa, ma non lo restituisce
    print(Decimal(testo.replace(",", ".")))


risultato = prezzo_stampato("16,90")
print("Risultato:", risultato)
