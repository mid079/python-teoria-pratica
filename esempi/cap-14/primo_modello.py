# primo_modello.py: una classe che descrive una tabella
from sqlmodel import Field, SQLModel, create_engine


class Libro(SQLModel, table=True):
    """Un libro: la classe è anche la tabella libro del database."""

    isbn: str = Field(primary_key=True)
    titolo: str
    prezzo_centesimi: int
    copie: int = 0


# il motore: qui un database in memoria
motore = create_engine("sqlite://")
# crea le tabelle di tutti i modelli
SQLModel.metadata.create_all(motore)

libro = Libro(
    isbn="9788800000017",
    titolo="I promessi sposi",
    prezzo_centesimi=1250,
    copie=3,
)
print(libro.titolo, libro.copie)
print(libro)
