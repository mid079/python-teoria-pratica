# Soluzione 21.4: il test della pagina di
# stato, su un database di prova con un libro
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from capoverso.database import crea_motore
from capoverso.modelli import Autore, Editore, Genere, Libro
from capoverso.sito import apri_sessione
from soluzione_21_3 import app


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    motore = crea_motore(f"sqlite:///{tmp_path / 'stato.db'}")
    with Session(motore) as prima:
        prima.add(
            Libro(
                isbn="9788800000062",
                titolo="Cuore",
                anno=2022,
                prezzo_centesimi=950,
                copie=4,
                editore=Editore(nome="Il Ponte"),
                genere=Genere(nome="ragazzi"),
                autori=[Autore(nome="Edmondo De Amicis")],
            )
        )
        prima.commit()

    def sessione_di_prova() -> Iterator[Session]:
        with Session(motore) as nuova:
            yield nuova

    app.dependency_overrides[apri_sessione] = sessione_di_prova
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_stato(client: TestClient) -> None:
    risposta = client.get("/stato")
    assert risposta.status_code == 200
    assert risposta.json() == {
        "stato": "ok",
        "ambiente": "sviluppo",
        "libri": 1,
    }
