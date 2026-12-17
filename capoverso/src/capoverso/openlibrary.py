"""Le schede dei libri da Open Library, a partire
dall'ISBN, con una piccola cache su file."""
import json
import logging
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import httpx

INDIRIZZO = "https://openlibrary.org"
TENTATIVI = 3  # quante volte si prova, prima di arrendersi

log = logging.getLogger(__name__)


class OpenLibraryNonRisponde(Exception):
    """Open Library non ha risposto,
    nemmeno dopo qualche tentativo."""


@dataclass
class Scheda:
    """I dati di un libro come li conosce Open Library."""

    isbn: str
    titolo: str
    autori: list[str]
    editore: str
    anno: int | None


def crea_client(user_agent: str) -> httpx.Client:
    """Un client HTTP per Open Library, che
    si presenta con il nome del programma."""
    return httpx.Client(
        base_url=INDIRIZZO,
        headers={"User-Agent": user_agent},
        timeout=10,
        follow_redirects=True,
    )


def chiedi(
    client: httpx.Client, percorso: str, attesa: float = 1.0
) -> dict[str, Any] | None:
    """Il JSON della risorsa; None se non esiste.
    Riprova in caso di errori di rete."""
    for tentativo in range(1, TENTATIVI + 1):
        try:
            risposta = client.get(percorso)
            # la risorsa non c'è: non è un guasto
            if risposta.status_code == 404:
                return None
            # i 5xx sono guasti del server: si riprova
            if risposta.status_code < 500:
                risposta.raise_for_status()
                dati: dict[str, Any] = risposta.json()
                return dati
            log.warning(
                "Tentativo %d per %s: risposta %d",
                tentativo,
                percorso,
                risposta.status_code,
            )
        # rete assente, tempo scaduto...
        except httpx.TransportError as errore:
            log.warning(
                "Tentativo %d per %s: %s",
                tentativo,
                percorso,
                errore,
            )
        if tentativo < TENTATIVI:
            # si aspetta un po' di più ogni volta
            time.sleep(attesa * tentativo)
    raise OpenLibraryNonRisponde(f"nessuna risposta per {percorso}")


def anno_da_testo(testo: str) -> int | None:
    """L'anno da una data scritta come capita:
    1988, March 1995, 12 aprile 2001."""
    ultime = testo.strip()[-4:]
    return int(ultime) if ultime.isdigit() else None


def scarica_scheda(
    client: httpx.Client, isbn: str, attesa: float = 1.0
) -> Scheda | None:
    """Scarica da Open Library la scheda
    dell'edizione e i nomi dei suoi autori."""
    edizione = chiedi(client, f"/isbn/{isbn}.json", attesa)
    if edizione is None:
        return None
    autori: list[str] = []
    for riferimento in edizione.get("authors", []):
        autore = chiedi(
            client, f"{riferimento['key']}.json", attesa
        )
        if autore is not None:
            autori.append(autore["name"])
    editori = edizione.get("publishers", [])
    return Scheda(
        isbn=isbn,
        # alcuni titoli finiscono con un punto
        titolo=edizione["title"].rstrip(". "),
        autori=autori,
        editore=editori[0] if editori else "",
        anno=anno_da_testo(edizione.get("publish_date", "")),
    )


def scheda_da_isbn(client: httpx.Client, isbn: str, cache: Path,
                   attesa: float = 1.0) -> Scheda | None:
    """La scheda del libro: dalla cache, se
    c'è già, altrimenti da Open Library."""
    file_cache = cache / f"{isbn}.json"
    if file_cache.exists():
        with open(file_cache, encoding="utf-8") as file:
            dati = json.load(file)
        return Scheda(
            dati["isbn"],
            dati["titolo"],
            dati["autori"],
            dati["editore"],
            dati["anno"],
        )
    scheda = scarica_scheda(client, isbn, attesa)
    if scheda is not None:
        cache.mkdir(parents=True, exist_ok=True)
        with open(file_cache, "w", encoding="utf-8") as file:
            json.dump(
                asdict(scheda), file, ensure_ascii=False, indent=2
            )
        log.info("Scheda di %s scaricata da Open Library", isbn)
    return scheda
