# primo_modello.py: una classe che descrive una tabella
from sqlmodel import Field, SQLModel, create_engine


class Libro(SQLModel, table=True):
    """Un libro: la classe è anche la tabella libro del database."""

    isbn: str = Field(primary_key=True)
    titolo: str
    prezzo_centesimi: int
    copie: int = 0


motore = create_engine("sqlite://")               # il motore: qui un database in memoria
SQLModel.metadata.create_all(motore)              # crea le tabelle di tutti i modelli

libro = Libro(isbn="9788800000017", titolo="I promessi sposi", prezzo_centesimi=1250, copie=3)
print(libro.titolo, libro.copie)
print(libro)
