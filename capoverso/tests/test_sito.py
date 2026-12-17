"""I test del sito: le API e le pagine, con un
database di prova in un file temporaneo."""
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from capoverso.database import crea_motore
from capoverso.modelli import (
    Autore,
    Editore,
    Genere,
    Libro,
    Prenotazione,
)
from capoverso.sito import app, apri_sessione


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    """Un client di prova, con il sito
    collegato a un database di tre libri."""
    motore = crea_motore(f"sqlite:///{tmp_path / 'sito.db'}")
    ponte = Editore(nome="Il Ponte")
    with Session(motore) as prima:
        prima.add_all(
            [
                Libro(
                    isbn="9788800000017",
                    titolo="I promessi sposi",
                    anno=2019,
                    prezzo_centesimi=1250,
                    copie=3,
                    editore=Editore(nome="Edizioni Lanterna"),
                    genere=Genere(nome="romanzo"),
                    autori=[Autore(nome="Alessandro Manzoni")],
                ),
                Libro(
                    isbn="9788800000031",
                    titolo="I Malavoglia",
                    anno=2018,
                    prezzo_centesimi=1050,
                    copie=0,
                    editore=ponte,
                    genere=Genere(nome="verismo"),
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
        prima.commit()

    def sessione_di_prova() -> Iterator[Session]:
        with Session(motore) as nuova:
            yield nuova

    # il sito usa il database di prova
    app.dependency_overrides[apri_sessione] = sessione_di_prova
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_elenco_dei_libri(client: TestClient) -> None:
    risposta = client.get("/api/libri")
    assert risposta.status_code == 200
    libri = risposta.json()
    assert [libro["titolo"] for libro in libri] == [
        "Cuore",
        "I Malavoglia",
        "I promessi sposi",
    ]
    assert libri[0] == {
        "isbn": "9788800000062",
        "titolo": "Cuore",
        "autori": ["Edmondo De Amicis"],
        "editore": "Il Ponte",
        "anno": 2022,
        "prezzo": "9.50",
        "disponibile": True,
    }


def test_libro_che_non_ce(client: TestClient) -> None:
    risposta = client.get("/api/libri/9788800000055")
    assert risposta.status_code == 404
    assert risposta.json() == {
        "detail": "l'ISBN 9788800000055 non è nel catalogo"
    }


def test_ricerca(client: TestClient) -> None:
    risposta = client.get("/api/cerca", params={"q": "SPOSI"})
    assert [libro["isbn"] for libro in risposta.json()] == [
        "9788800000017"
    ]


def test_prenotazione_in_json(client: TestClient) -> None:
    risposta = client.post(
        "/api/prenotazioni",
        json={"isbn": "9788800000031", "nome": "Giulia Neri"},
    )
    assert risposta.status_code == 201
    assert risposta.json() == {
        "numero": 1,
        "titolo": "I Malavoglia",
        "nome": "Giulia Neri",
    }


def test_prenotazione_senza_nome(client: TestClient) -> None:
    risposta = client.post(
        "/api/prenotazioni", json={"isbn": "9788800000031"}
    )
    assert risposta.status_code == 422
    assert risposta.json()["detail"][0]["loc"] == ["body", "nome"]


def test_pagina_del_catalogo(client: TestClient) -> None:
    risposta = client.get("/")
    assert risposta.status_code == 200
    assert "text/html" in risposta.headers["content-type"]
    assert (
        '<a href="/libri/9788800000031">I Malavoglia</a>'
        in risposta.text
    )
    assert "da ordinare" in risposta.text


def test_pagina_di_un_libro(client: TestClient) -> None:
    risposta = client.get("/libri/9788800000062")
    assert "<h1>Cuore</h1>" in risposta.text
    assert "9,50 euro" in risposta.text


def test_modulo_di_prenotazione(
    client: TestClient, tmp_path: Path
) -> None:
    risposta = client.post(
        "/libri/9788800000062/prenota",
        data={"nome": "Anna Rossi", "telefono": "333 1234567"},
    )
    assert "Grazie, Anna Rossi!" in risposta.text
    with Session(
        crea_motore(f"sqlite:///{tmp_path / 'sito.db'}")
    ) as controllo:
        prenotazione = controllo.exec(select(Prenotazione)).one()
        assert prenotazione.cliente.telefono == "333 1234567"
