# sql_sotto.py: il SQL che SQLModel scrive al posto nostro
from sqlalchemy.schema import CreateTable
from sqlmodel import select

from libreria_prova import Libro, apri_libreria

sessione = apri_libreria()
print(CreateTable(Libro.__table__).compile(sessione.get_bind()))

domanda = (
    select(Libro)
    .where(Libro.prezzo_centesimi < 1000)
    .order_by(Libro.titolo)
)
print(domanda)
