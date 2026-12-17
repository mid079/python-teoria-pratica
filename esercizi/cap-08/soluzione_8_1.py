# Soluzione 8.1: un programma che usa il modulo conversioni
from conversioni import euro, prezzo_da_testo

primo = prezzo_da_testo("12,5")
secondo = prezzo_da_testo(" 8.90 ")
print(f"Totale: {euro(primo + secondo)} euro")
