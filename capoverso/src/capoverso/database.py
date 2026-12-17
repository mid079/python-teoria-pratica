"""Il database di Capoverso: il motore, l'importazione
dei dati, le vendite e i riepiloghi."""
import csv
import json
import logging
from collections.abc import Sequence
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Any

from sqlalchemy import Engine, event, func, update
from sqlmodel import Session, SQLModel, col, create_engine, select

from capoverso.errori import GiacenzaInsufficiente
from capoverso.modelli import (
    Autore,
    Cliente,
    Editore,
    Genere,
    Libro,
    Prenotazione,
    RigaVendita,
    StatoPrenotazione,
    Vendita,
    da_centesimi,
    in_centesimi,
)
from capoverso.openlibrary import Scheda

log = logging.getLogger(__name__)  # il registro di questo modulo


@event.listens_for(Engine, "connect")
def attiva_chiavi_esterne(connessione: Any, _: Any) -> None:
    """A ogni nuova connessione, chiede a SQLite
    di far rispettare le chiavi esterne."""
    connessione.execute("PRAGMA foreign_keys = ON")


def crea_motore(indirizzo: str) -> Engine:
    """Il motore del database all'indirizzo
    dato, con le tabelle già create."""
    motore = create_engine(indirizzo)
    # crea le tabelle che mancano
    SQLModel.metadata.create_all(motore)
    return motore


def importa_catalogo(
    sessione: Session, libri: Sequence[Libro]
) -> None:
    """Aggiunge al database i libri, con
    i loro editori, generi e autori."""
    sessione.add_all(libri)
    sessione.commit()


def importa_storico(sessione: Session, percorso: Path) -> int:
    """Porta nel database le vendite dello storico,
    una vendita per riga; ne restituisce il numero."""
    importate = 0
    with open(percorso, encoding="utf-8", newline="") as file:
        for dati in csv.DictReader(file):
            riga = RigaVendita(
                libro_isbn=dati["isbn"],
                copie=int(dati["copie"]),
                prezzo_centesimi=in_centesimi(
                    Decimal(dati["prezzo"])
                ),
            )
            sessione.add(
                Vendita(
                    data=date.fromisoformat(dati["data"]),
                    righe=[riga],
                )
            )
            importate += 1
    sessione.commit()  # tutto lo storico in una transazione
    return importate


def importa_prenotazioni(sessione: Session, percorso: Path) -> int:
    """Porta nel database le prenotazioni del file
    JSON, se c'è; ne restituisce il numero."""
    if not percorso.exists():
        return 0
    with open(percorso, encoding="utf-8") as file:
        elenco = json.load(file)
    for dati in elenco:
        cliente = Cliente(
            nome=dati["cliente"]["nome"],
            telefono=dati["cliente"]["telefono"],
            tessera=dati["cliente"]["tessera"],
        )
        sessione.add(Prenotazione(
            numero=dati["numero"],
            libro_isbn=dati["isbn"],
            cliente=cliente,
            stato=StatoPrenotazione(dati["stato"]),
        ))
    sessione.commit()
    return len(elenco)


def registra_vendita(sessione: Session, vendita: Vendita) -> int:
    """Registra la vendita e scarica le copie, tutto
    o niente; restituisce il numero della vendita."""
    sessione.add(vendita)
    for riga in vendita.righe:
        # Lo stesso UPDATE del capitolo 13:
        # toglie le copie solo se ci sono davvero
        scarico = sessione.exec(
            update(Libro)
            .where(
                col(Libro.isbn) == riga.libro.isbn,
                col(Libro.copie) >= riga.copie,
            )
            .values(copie=col(Libro.copie) - riga.copie)
        )
        if scarico.rowcount == 0:
            messaggio = f"{riga.libro.titolo}: esaurito"
            # annulla tutto: vendita, righe, copie
            sessione.rollback()
            log.warning("Vendita annullata: %s", messaggio)
            raise GiacenzaInsufficiente(messaggio)
    sessione.commit()
    # dopo il commit il numero c'è sempre
    assert vendita.id is not None
    log.info(
        "Vendita n. %d registrata, %s euro",
        vendita.id,
        vendita.pagato,
    )
    return vendita.id


def libera_scadute(
    sessione: Session, giorni_per_ritirare: int, giorno: date
) -> list[Prenotazione]:
    """Annulla le prenotazioni arrivate e non ritirate
    entro la scadenza; restituisce le liberate."""
    domanda = select(Prenotazione).where(
        Prenotazione.stato == StatoPrenotazione.ARRIVATA
    )
    liberate: list[Prenotazione] = []
    for prenotazione in sessione.exec(domanda).all():
        scadenza = prenotazione.scadenza(giorni_per_ritirare)
        if scadenza is not None and giorno > scadenza:
            prenotazione.passa_a(
                StatoPrenotazione.ANNULLATA, giorno
            )
            liberate.append(prenotazione)
            log.info(
                "Prenotazione n. %d liberata: scaduta il %s",
                prenotazione.numero,
                scadenza,
            )
    sessione.commit()
    return liberate


def riepilogo(sessione: Session) -> tuple[int, Decimal]:
    """Il numero delle vendite e l'incasso, già tolti gli sconti."""
    vendite = sessione.exec(
        select(func.count(col(Vendita.id)))
    ).one()
    if vendite == 0:
        return 0, Decimal("0.00")
    sconti = sessione.exec(
        select(func.sum(Vendita.sconto_centesimi))
    ).one()
    lordo = sessione.exec(
        select(
            func.sum(
                col(RigaVendita.prezzo_centesimi)
                * col(RigaVendita.copie)
            )
        )
    ).one()
    return vendite, da_centesimi(lordo - sconti)


def piu_venduti(
    sessione: Session, quanti: int = 3
) -> list[tuple[str, int]]:
    """I titoli più venduti, con le copie, dal primo in giù."""
    venduti = func.sum(RigaVendita.copie).label("venduti")
    domanda = (
        select(Libro.titolo, venduti)
        .join(RigaVendita)
        .group_by(col(Libro.isbn))
        .order_by(venduti.desc())
        .limit(quanti)
    )
    classifica: list[tuple[str, int]] = []
    for titolo, copie in sessione.exec(domanda):
        classifica.append((titolo, copie))
    return classifica


def libro_da_scheda(
    sessione: Session,
    scheda: Scheda,
    genere: str,
    prezzo: Decimal,
    copie: int,
) -> Libro:
    """Un libro nuovo con i dati della scheda;
    editore, genere e autori già noti si riusano."""
    editore = sessione.exec(
        select(Editore).where(Editore.nome == scheda.editore)
    ).first()
    if editore is None:
        editore = Editore(nome=scheda.editore)
    trovato = sessione.exec(
        select(Genere).where(Genere.nome == genere)
    ).first()
    if trovato is None:
        trovato = Genere(nome=genere)
    autori: list[Autore] = []
    for nome in scheda.autori:
        autore = sessione.exec(
            select(Autore).where(Autore.nome == nome)
        ).first()
        if autore is None:
            autore = Autore(nome=nome)
        autori.append(autore)
    # 0: anno da completare
    anno = scheda.anno if scheda.anno is not None else 0
    return Libro(isbn=scheda.isbn, titolo=scheda.titolo, anno=anno,
                 prezzo_centesimi=in_centesimi(prezzo), copie=copie,
                 editore=editore, genere=trovato, autori=autori)
