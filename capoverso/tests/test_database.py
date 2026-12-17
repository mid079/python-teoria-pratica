"""I test del database: le vendite, le
transazioni, l'importazione e le prenotazioni."""
import logging
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest
from sqlmodel import Session

from capoverso.catalogo import Catalogo
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_prenotazioni,
    importa_storico,
    libera_scadute,
    libro_da_scheda,
    piu_venduti,
    registra_vendita,
    riepilogo,
)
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
)
from capoverso.openlibrary import Scheda


def test_database_vuoto(sessione: Session) -> None:
    assert riepilogo(sessione) == (0, Decimal("0.00"))
    assert piu_venduti(sessione) == []


def test_vendita_registrata(
    sessione: Session, catalogo: Catalogo
) -> None:
    vendita = Vendita(sconto_centesimi=110)
    vendita.aggiungi(catalogo.libro("9788800000017"))
    vendita.aggiungi(catalogo.libro("9788800000062"))
    assert registra_vendita(sessione, vendita) == 1
    assert catalogo.libro("9788800000017").copie == 2
    assert riepilogo(sessione) == (1, Decimal("20.90"))


def test_vendita_tutta_o_niente(
    sessione: Session,
    catalogo: Catalogo,
    caplog: pytest.LogCaptureFixture,
) -> None:
    vendita = Vendita()
    # Cuore: ci sono copie
    vendita.aggiungi(catalogo.libro("9788800000062"))
    # I Malavoglia sono esauriti: la riga si scrive
    # a mano, perché aggiungi() la rifiuterebbe
    vendita.righe.append(
        RigaVendita(
            libro=catalogo.libro("9788800000031"),
            prezzo_centesimi=1050,
        )
    )
    with pytest.raises(GiacenzaInsufficiente):
        registra_vendita(sessione, vendita)
    assert catalogo.libro("9788800000062").copie == 4
    assert caplog.record_tuples == [
        (
            "capoverso.database",
            logging.WARNING,
            "Vendita annullata: I Malavoglia: esaurito",
        )
    ]
    assert riepilogo(sessione) == (0, Decimal("0.00"))


def test_due_casse(tmp_path: Path) -> None:
    motore = crea_motore(f"sqlite:///{tmp_path / 'prova.db'}")
    with Session(motore) as sessione:
        importa_catalogo(
            sessione,
            [
                Libro(
                    isbn="9788800000055",
                    titolo="La coscienza di Zeno",
                    anno=2017,
                    prezzo_centesimi=1300,
                    copie=1,
                    editore=Editore(nome="Edizioni del Borgo"),
                    genere=Genere(nome="romanzo"),
                    autori=[Autore(nome="Italo Svevo")],
                )
            ],
        )
    with Session(motore) as cassa_1, Session(motore) as cassa_2:
        vendita_1 = Vendita()
        vendita_1.aggiungi(Catalogo(cassa_1).libro("9788800000055"))
        vendita_2 = Vendita()
        # anche qui c'è una copia
        vendita_2.aggiungi(Catalogo(cassa_2).libro("9788800000055"))
        assert registra_vendita(cassa_1, vendita_1) == 1
        with pytest.raises(GiacenzaInsufficiente):
            registra_vendita(cassa_2, vendita_2)


def test_storico_e_classifica(
    sessione: Session, tmp_path: Path
) -> None:
    percorso = tmp_path / "storico.csv"
    percorso.write_text(
        "data,isbn,titolo,copie,prezzo\n"
        "2025-03-01,9788800000062,Cuore,1,9.50\n"
        "2025-03-02,9788800000017,I promessi sposi,2,12.50\n"
        "2025-03-02,9788800000062,Cuore,2,9.50\n",
        encoding="utf-8",
    )
    assert importa_storico(sessione, percorso) == 3
    assert piu_venduti(sessione, 1) == [("Cuore", 3)]
    assert riepilogo(sessione) == (3, Decimal("53.50"))


def test_prenotazioni_dal_file_json(
    sessione: Session, tmp_path: Path
) -> None:
    percorso = tmp_path / "prenotazioni.json"
    percorso.write_text(
        '[{"numero": 1, "isbn": "9788800000031", "titolo": "I Malavoglia",'
        ' "cliente": {"nome": "Marco Bianchi", "telefono": "", "tessera": false},'
        ' "stato": "ordinata"}]',
        encoding="utf-8",
    )
    assert importa_prenotazioni(sessione, percorso) == 1
    prenotazione = sessione.get(Prenotazione, 1)
    assert prenotazione is not None
    assert prenotazione.stato == StatoPrenotazione.ORDINATA
    assert prenotazione.stato == StatoPrenotazione.ORDINATA


def test_nessun_file_di_prenotazioni(
    sessione: Session, tmp_path: Path
) -> None:
    assert (
        importa_prenotazioni(
            sessione, tmp_path / "prenotazioni.json"
        )
        == 0
    )


def test_prenotazioni_scadute(
    sessione: Session, catalogo: Catalogo
) -> None:
    cuore = catalogo.libro("9788800000062")
    arrivata = Prenotazione(
        libro=cuore,
        cliente=Cliente(nome="Anna Rossi"),
        stato=StatoPrenotazione.ARRIVATA,
        data_stato=date(2026, 11, 20),
    )
    recente = Prenotazione(
        libro=cuore,
        cliente=Cliente(nome="Marco Bianchi"),
        stato=StatoPrenotazione.ARRIVATA,
        data_stato=date(2026, 12, 10),
    )
    ordinata = Prenotazione(
        libro=cuore,
        cliente=Cliente(nome="Giulia Neri"),
        stato=StatoPrenotazione.ORDINATA,
        data_stato=date(2026, 11, 1),
    )
    sessione.add_all([arrivata, recente, ordinata])
    sessione.commit()
    liberate = libera_scadute(sessione, 15, date(2026, 12, 17))
    assert liberate == [arrivata]
    assert arrivata.stato == StatoPrenotazione.ANNULLATA
    assert arrivata.data_stato == date(2026, 12, 17)
    assert recente.stato == StatoPrenotazione.ARRIVATA


def test_libro_da_scheda_riusa_i_nomi(sessione: Session) -> None:
    scheda = Scheda(
        "9788804492948",
        "La coscienza di Zeno",
        ["Italo Svevo"],
        "Il Ponte",
        1988,
    )
    libro = libro_da_scheda(
        sessione, scheda, "romanzo", Decimal("12.00"), 2
    )
    sessione.add(libro)
    sessione.commit()
    # Il Ponte c'era già
    assert libro.editore is not None and libro.editore.id == 2
    assert (
        libro.genere is not None and libro.genere.nome == "romanzo"
    )
    assert (
        str(libro)
        == "La coscienza di Zeno, Italo Svevo (Il Ponte, 1988)"
    )
