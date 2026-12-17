# interrogare.py: SELECT, WHERE e ORDER BY scritti in Python
from sqlmodel import select

from libreria_prova import Libro, apri_libreria

sessione = apri_libreria()

domanda = (
    select(Libro)
    .where(Libro.prezzo_centesimi < 1000)
    .order_by(Libro.titolo)
)
# ogni risultato è un oggetto Libro
for libro in sessione.exec(domanda):
    print(f"{libro.titolo:<28}{libro.prezzo_centesimi:>6}")

ragazzi = sessione.exec(
    select(Libro).where(Libro.genere == "ragazzi")
).all()
print(len(ragazzi), "libri per ragazzi")

primo = sessione.exec(select(Libro).where(Libro.copie == 0)).first()
print(primo.titolo if primo else "nessun libro esaurito")
