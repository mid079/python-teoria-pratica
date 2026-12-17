# libreria_prova.py: il modello Libro e un
# database in memoria con gli otto libri
from sqlmodel import Field, Session, SQLModel, create_engine


class Libro(SQLModel, table=True):
    isbn: str = Field(primary_key=True)
    titolo: str
    genere: str
    prezzo_centesimi: int
    copie: int = 0


LIBRI = [
    Libro(
        isbn="9788800000017",
        titolo="I promessi sposi",
        genere="romanzo",
        prezzo_centesimi=1250,
        copie=3,
    ),
    Libro(
        isbn="9788800000024",
        titolo="Il fu Mattia Pascal",
        genere="romanzo",
        prezzo_centesimi=990,
        copie=2,
    ),
    Libro(
        isbn="9788800000031",
        titolo="I Malavoglia",
        genere="romanzo",
        prezzo_centesimi=1050,
        copie=0,
    ),
    Libro(
        isbn="9788800000048",
        titolo="Le avventure di Pinocchio",
        genere="ragazzi",
        prezzo_centesimi=890,
        copie=5,
    ),
    Libro(
        isbn="9788800000055",
        titolo="La coscienza di Zeno",
        genere="romanzo",
        prezzo_centesimi=1300,
        copie=1,
    ),
    Libro(
        isbn="9788800000062",
        titolo="Cuore",
        genere="ragazzi",
        prezzo_centesimi=950,
        copie=4,
    ),
    Libro(
        isbn="9788800000079",
        titolo="Il piacere",
        genere="romanzo",
        prezzo_centesimi=1100,
        copie=2,
    ),
    Libro(
        isbn="9788800000086",
        titolo="Myricae",
        genere="poesia",
        prezzo_centesimi=750,
        copie=3,
    ),
]


def apri_libreria():
    """Una sessione su un database in memoria,
    con gli otto libri già salvati."""
    motore = create_engine("sqlite://")
    SQLModel.metadata.create_all(motore)
    sessione = Session(motore)
    sessione.add_all(LIBRI)
    sessione.commit()
    return sessione
