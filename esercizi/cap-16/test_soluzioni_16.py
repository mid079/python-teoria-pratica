# Soluzioni 16.3 e 16.4: due casi delle
# schede, provati con risposte finte
from pathlib import Path

import httpx

from capoverso.openlibrary import scheda_da_isbn


def client_finto(
    risposte: dict[str, dict[str, object]],
) -> httpx.Client:
    """Un client che risponde con i dizionari
    dati, per percorso, e con 404 per il resto."""

    def rispondi(richiesta: httpx.Request) -> httpx.Response:
        if richiesta.url.path in risposte:
            return httpx.Response(
                200, json=risposte[richiesta.url.path]
            )
        return httpx.Response(404)

    return httpx.Client(
        base_url="https://openlibrary.org",
        transport=httpx.MockTransport(rispondi),
    )


# esercizio 16.3
def test_senza_data_di_pubblicazione(tmp_path: Path) -> None:
    client = client_finto(
        {
            "/isbn/9788804492948.json": {
                "title": "La coscienza di Zeno",
                "publishers": ["Mondadori"],
            },
        }
    )
    scheda = scheda_da_isbn(client, "9788804492948", tmp_path)
    assert scheda is not None
    assert scheda.anno is None
    assert scheda.autori == []


def test_due_autori(tmp_path: Path) -> None:  # esercizio 16.4
    client = client_finto(
        {
            "/isbn/9788804492948.json": {
                "title": "Novelle per l'inverno",
                "publishers": ["Edizioni del Borgo"],
                "publish_date": "2024",
                "authors": [
                    {"key": "/authors/OL1A"},
                    {"key": "/authors/OL2A"},
                ],
            },
            "/authors/OL1A.json": {"name": "Giovanni Verga"},
            "/authors/OL2A.json": {"name": "Luigi Pirandello"},
        }
    )
    scheda = scheda_da_isbn(client, "9788804492948", tmp_path)
    assert scheda is not None
    assert scheda.autori == ["Giovanni Verga", "Luigi Pirandello"]
