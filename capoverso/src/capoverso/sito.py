"""Il sito di Capoverso: le API in JSON
e le pagine HTML per i clienti."""
import logging
from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager
from decimal import Decimal
from functools import cache
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import Engine
from sqlmodel import Session, SQLModel

from capoverso.banco import FILE_DATABASE
from capoverso.catalogo import Catalogo
from capoverso.configurazione import (
    carica_configurazione,
    configura_log,
)
from capoverso.database import crea_motore
from capoverso.errori import CapoversoErrore
from capoverso.modelli import Cliente, Libro, Prenotazione

CARTELLA = Path(__file__).parent
log = logging.getLogger(__name__)
configurazione = carica_configurazione()
IN_PRODUZIONE = configurazione["sito"]["ambiente"] == "produzione"


@asynccontextmanager
async def ciclo_di_vita(app: FastAPI) -> AsyncIterator[None]:
    """Quello che il sito fa all'avvio, prima della
    prima richiesta: qui, preparare il registro."""
    configura_log(configurazione)
    log.info(
        "Sito avviato, ambiente: %s",
        configurazione["sito"]["ambiente"],
    )
    yield  # da qui il sito serve le richieste, fino allo stop


app = FastAPI(
    title="Capoverso",
    description="Il catalogo della libreria Capoverso",
    lifespan=ciclo_di_vita,
    # in produzione, niente pagine
    docs_url=None if IN_PRODUZIONE else "/docs",
    # che descrivono le API a tutti
    redoc_url=None if IN_PRODUZIONE else "/redoc",
    openapi_url=None if IN_PRODUZIONE else "/openapi.json",
)
app.mount(
    "/static",
    StaticFiles(directory=CARTELLA / "static"),
    name="static",
)
pagine = Jinja2Templates(directory=CARTELLA / "templates")
# niente righe vuote al posto dei {% ... %}
pagine.env.trim_blocks = True
pagine.env.lstrip_blocks = True


# --- La sessione del database, una per ogni richiesta ---

@cache  # il motore si crea una volta sola
def motore() -> Engine:
    # vuoto: quello del pacchetto
    percorso = configurazione["sito"]["database"] or FILE_DATABASE
    return crea_motore(f"sqlite:///{percorso}")


def apri_sessione() -> Iterator[Session]:
    """Una sessione nuova per ogni richiesta,
    chiusa quando la risposta è partita."""
    with Session(motore()) as nuova:
        yield nuova


SessioneDb = Annotated[Session, Depends(apri_sessione)]


# --- I modelli dell'API: quello che
# i clienti vedono di un libro ---

class LibroPubblico(SQLModel):
    """Un libro come lo vede chi consulta
    il catalogo: senza dati interni."""

    isbn: str
    titolo: str
    autori: list[str]
    editore: str
    anno: int
    prezzo: Decimal
    disponibile: bool


class RichiestaPrenotazione(SQLModel):
    """I dati che servono per prenotare un libro."""

    isbn: str
    nome: str
    telefono: str = ""


class PrenotazioneRegistrata(SQLModel):
    numero: int
    titolo: str
    nome: str


def pubblico(libro: Libro) -> LibroPubblico:
    """Dal libro del database al libro dell'API."""
    return LibroPubblico(
        isbn=libro.isbn,
        titolo=libro.titolo,
        autori=[autore.nome for autore in libro.autori],
        editore=libro.editore.nome if libro.editore else "",
        anno=libro.anno,
        prezzo=libro.prezzo,
        disponibile=libro.disponibile,
    )


def trova(catalogo: Catalogo, isbn: str) -> Libro:
    """Il libro con quell'ISBN; se non va, una risposta 404."""
    try:
        return catalogo.libro(isbn)
    except CapoversoErrore as errore:
        raise HTTPException(
            status_code=404, detail=str(errore)
        ) from errore


def prenota(
    sessione: SessioneDb, libro: Libro, nome: str, telefono: str
) -> Prenotazione:
    """Registra la prenotazione di un libro per un cliente nuovo."""
    prenotazione = Prenotazione(
        libro=libro, cliente=Cliente(nome=nome, telefono=telefono)
    )
    sessione.add(prenotazione)
    sessione.commit()
    log.info(
        "Prenotazione n. %s dal sito: %s",
        prenotazione.numero,
        libro.isbn,
    )
    return prenotazione


# --- Le API in JSON ---

@app.get("/api/libri")
def elenco_libri(sessione: SessioneDb) -> list[LibroPubblico]:
    """Tutti i libri del catalogo, in ordine di titolo."""
    return [pubblico(libro) for libro in Catalogo(sessione)]


@app.get("/api/libri/{isbn}")
def un_libro(isbn: str, sessione: SessioneDb) -> LibroPubblico:
    """Un libro, cercato per ISBN."""
    return pubblico(trova(Catalogo(sessione), isbn))


@app.get("/api/cerca")
def cerca_libri(
    q: str, sessione: SessioneDb
) -> list[LibroPubblico]:
    """I libri con la parola q nel titolo."""
    return [
        pubblico(libro)
        for libro in Catalogo(sessione).cerca(q)
    ]


@app.post("/api/prenotazioni", status_code=201)
def nuova_prenotazione(
    richiesta: RichiestaPrenotazione, sessione: SessioneDb
) -> PrenotazioneRegistrata:
    """Prenota un libro: i dati arrivano
    in JSON, nel corpo della richiesta."""
    libro = trova(Catalogo(sessione), richiesta.isbn)
    prenotazione = prenota(
        sessione, libro, richiesta.nome, richiesta.telefono
    )
    assert prenotazione.numero is not None
    return PrenotazioneRegistrata(
        numero=prenotazione.numero,
        titolo=libro.titolo,
        nome=richiesta.nome,
    )


# --- Le pagine HTML ---

@app.get("/", response_class=HTMLResponse)
def pagina_catalogo(
    request: Request, sessione: SessioneDb, q: str = ""
) -> HTMLResponse:
    """Il catalogo, tutto o filtrato dalla ricerca."""
    catalogo = Catalogo(sessione)
    libri = catalogo.cerca(q) if q else list(catalogo)
    return pagine.TemplateResponse(
        request, "catalogo.html", {"libri": libri, "q": q}
    )


@app.get("/libri/{isbn}", response_class=HTMLResponse)
def pagina_libro(
    request: Request, isbn: str, sessione: SessioneDb
) -> HTMLResponse:
    """La scheda di un libro, con il modulo per prenotarlo."""
    libro = trova(Catalogo(sessione), isbn)
    return pagine.TemplateResponse(
        request, "libro.html", {"libro": libro}
    )


@app.post("/libri/{isbn}/prenota", response_class=HTMLResponse)
def pagina_prenotazione(
    request: Request,
    isbn: str,
    sessione: SessioneDb,
    nome: Annotated[str, Form()],
    telefono: Annotated[str, Form()] = "",
) -> HTMLResponse:
    """Riceve il modulo di prenotazione e mostra la conferma."""
    libro = trova(Catalogo(sessione), isbn)
    prenotazione = prenota(
        sessione, libro, nome.strip(), telefono.strip()
    )
    return pagine.TemplateResponse(
        request,
        "prenotazione.html",
        {"prenotazione": prenotazione},
    )
