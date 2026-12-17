# Soluzione 17.4: i test del sito di prova, con TestClient
from fastapi.testclient import TestClient

from soluzione_17_1 import app

client = TestClient(app)


def test_libro_che_ce() -> None:
    risposta = client.get("/libri/9788800000062")
    assert risposta.status_code == 200
    assert risposta.json() == {
        "isbn": "9788800000062",
        "titolo": "Cuore",
    }


def test_libro_che_non_ce() -> None:
    risposta = client.get("/libri/9788800000000")
    assert risposta.status_code == 404
    assert risposta.json() == {"detail": "Libro non trovato"}


def test_tutti_i_libri() -> None:
    assert len(client.get("/libri").json()) == 2
