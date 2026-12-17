"""Le fixture condivise dai test di Capoverso."""
from collections.abc import Iterator

import pytest
from sqlmodel import Session

from capoverso.catalogo import Catalogo
from capoverso.database import crea_motore
from capoverso.modelli import Autore, Editore, Genere, Libro


@pytest.fixture
def sessione() -> Iterator[Session]:
    """Un database nuovo in memoria,
    con tre libri, per ogni test."""
    # sqlite:// senza file: in memoria
    motore = crea_motore("sqlite://")
    ponte = Editore(nome="Il Ponte")
    romanzo = Genere(nome="romanzo")
    with Session(motore) as sessione:
        sessione.add_all(
            [
                Libro(
                    isbn="9788800000017",
                    titolo="I promessi sposi",
                    anno=2019,
                    prezzo_centesimi=1250,
                    copie=3,
                    editore=Editore(nome="Edizioni Lanterna"),
                    genere=romanzo,
                    autori=[Autore(nome="Alessandro Manzoni")],
                ),
                Libro(
                    isbn="9788800000031",
                    titolo="I Malavoglia",
                    anno=2018,
                    prezzo_centesimi=1050,
                    copie=0,
                    editore=ponte,
                    genere=romanzo,
                    autori=[Autore(nome="Giovanni Verga")],
                ),
                Libro(
                    isbn="9788800000062",
                    titolo="Cuore",
                    anno=2022,
                    prezzo_centesimi=950,
                    copie=4,
                    editore=ponte,
                    genere=Genere(nome="ragazzi"),
                    autori=[Autore(nome="Edmondo De Amicis")],
                ),
            ]
        )
        sessione.commit()
        yield sessione


@pytest.fixture
def catalogo(sessione: Session) -> Catalogo:
    """Il catalogo dei tre libri di prova."""
    return Catalogo(sessione)
