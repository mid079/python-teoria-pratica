# Enum: un insieme chiuso di valori con
# un nome, al posto delle stringhe sparse
from enum import Enum


class StatoPrenotazione(Enum):
    RICHIESTA = "richiesta"
    ORDINATA = "ordinata"
    ARRIVATA = "arrivata"
    RITIRATA = "ritirata"
    ANNULLATA = "annullata"


stato = StatoPrenotazione.RICHIESTA
print(stato)
print(stato.name, stato.value)
print(stato == StatoPrenotazione.RICHIESTA)

print(StatoPrenotazione("arrivata"))     # dal valore al membro
for membro in StatoPrenotazione:
    print(membro.value)

try:
    StatoPrenotazione("sospesa")
except ValueError as errore:
    print(f"Errore: {errore}")
