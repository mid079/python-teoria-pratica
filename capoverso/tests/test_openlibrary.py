"""I test delle schede di Open Library, con risposte
finte: nessuna richiesta esce dal computer."""
import json
from pathlib import Path

import httpx
import pytest

from capoverso.openlibrary import (
    OpenLibraryNonRisponde,
    Scheda,
    anno_da_testo,
    scheda_da_isbn,
)

EDIZIONE = {
    "title": "La coscienza di Zeno.",
    "publishers": ["Mondadori"],
    "publish_date": "1988",
    "authors": [{"key": "/authors/OL298044A"}],
}
AUTORE = {"name": "Italo Svevo"}


def risponde_open_library(
    richiesta: httpx.Request,
) -> httpx.Response:
    """Un Open Library finto: conosce
    un'edizione e il suo autore."""
    if richiesta.url.path == "/isbn/9788804492948.json":
        return httpx.Response(200, json=EDIZIONE)
    if richiesta.url.path == "/authors/OL298044A.json":
        return httpx.Response(200, json=AUTORE)
    return httpx.Response(404)


def client_finto(gestore: httpx.MockTransport) -> httpx.Client:
    return httpx.Client(
        base_url="https://openlibrary.org",
        transport=gestore,
    )


def test_scheda_scaricata_e_salvata(tmp_path: Path) -> None:
    client = client_finto(
        httpx.MockTransport(risponde_open_library)
    )
    scheda = scheda_da_isbn(client, "9788804492948", tmp_path)
    assert scheda == Scheda(
        "9788804492948",
        "La coscienza di Zeno",
        ["Italo Svevo"],
        "Mondadori",
        1988,
    )
    salvata = json.loads(
        (tmp_path / "9788804492948.json").read_text(
            encoding="utf-8"
        )
    )
    assert salvata["titolo"] == "La coscienza di Zeno"


def test_isbn_sconosciuto(tmp_path: Path) -> None:
    client = client_finto(
        httpx.MockTransport(risponde_open_library)
    )
    assert scheda_da_isbn(client, "9788800000017", tmp_path) is None


def test_la_cache_evita_la_rete(tmp_path: Path) -> None:
    richieste: list[str] = []

    def conta(richiesta: httpx.Request) -> httpx.Response:
        richieste.append(richiesta.url.path)
        return risponde_open_library(richiesta)

    client = client_finto(httpx.MockTransport(conta))
    scheda_da_isbn(client, "9788804492948", tmp_path)
    # la seconda volta, dalla cache
    scheda_da_isbn(client, "9788804492948", tmp_path)
    assert richieste == [
        "/isbn/9788804492948.json",
        "/authors/OL298044A.json",
    ]


def test_riprova_dopo_un_guasto(tmp_path: Path) -> None:
    risposte = [
        httpx.Response(503),
        httpx.Response(200, json=EDIZIONE),
        httpx.Response(200, json=AUTORE),
    ]

    def prima_guasto(richiesta: httpx.Request) -> httpx.Response:
        return risposte.pop(0)

    client = client_finto(httpx.MockTransport(prima_guasto))
    scheda = scheda_da_isbn(
        client, "9788804492948", tmp_path, attesa=0
    )
    assert scheda is not None and scheda.autori == ["Italo Svevo"]


def test_rete_assente(tmp_path: Path) -> None:
    def nessuna_rete(richiesta: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("rete assente", request=richiesta)

    client = client_finto(httpx.MockTransport(nessuna_rete))
    with pytest.raises(OpenLibraryNonRisponde):
        scheda_da_isbn(client, "9788804492948", tmp_path, attesa=0)


@pytest.mark.parametrize(
    ("testo", "anno"),
    [
        ("1988", 1988),
        ("March 1995", 1995),
        ("12 aprile 2001", 2001),
        ("", None),
        ("s.d.", None),
    ],
)
def test_anno_da_testo(testo: str, anno: int | None) -> None:
    assert anno_da_testo(testo) == anno
