# Il carrello con while True, break e continue
from decimal import Decimal

totale = Decimal("0")
numero_libri = 0

while True:                          # ripeti per sempre...
    testo = input("Prezzo (fine per chiudere): ")
    if testo == "fine":
        break                        # ...finché break non interrompe il ciclo
    if testo == "":
        continue                     # Invio a vuoto: torna subito alla domanda
    prezzo = Decimal(testo.replace(",", "."))
    if prezzo <= 0:
        print("Il prezzo deve essere maggiore di zero")
        continue
    totale += prezzo                 # come totale = totale + prezzo
    numero_libri += 1

print(f"{numero_libri} libri, totale {totale} euro")
