# sessione.py: salvare un oggetto nel database e ritrovarlo
from sqlmodel import Field, Session, SQLModel, create_engine


class Libro(SQLModel, table=True):
    isbn: str = Field(primary_key=True)
    titolo: str
    prezzo_centesimi: int
    copie: int = 0


motore = create_engine("sqlite://")
SQLModel.metadata.create_all(motore)

with Session(motore) as sessione:
    sessione.add(
        Libro(
            isbn="9788800000017",
            titolo="I promessi sposi",
            prezzo_centesimi=1250,
            copie=3,
        )
    )
    sessione.add(
        Libro(
            isbn="9788800000062",
            titolo="Cuore",
            prezzo_centesimi=950,
            copie=4,
        )
    )
    sessione.commit()  # i due INSERT, in una transazione

    # cerca per chiave primaria
    libro = sessione.get(Libro, "9788800000062")
    print(libro.titolo, libro.copie)
    print(sessione.get(Libro, "9788800000000"))
