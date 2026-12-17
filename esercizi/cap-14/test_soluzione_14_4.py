# Soluzione 14.4: lo stato di una prenotazione sopravvive al commit
from sqlmodel import Session

from capoverso.database import crea_motore
from capoverso.modelli import (
    Cliente,
    Libro,
    Prenotazione,
    StatoPrenotazione,
)


def test_stato_salvato_e_riletto() -> None:
    motore = crea_motore("sqlite://")
    with Session(motore) as sessione:
        libro = Libro(
            isbn="9788800000031",
            titolo="I Malavoglia",
            anno=2018,
            prezzo_centesimi=1050,
        )
        prenotazione = Prenotazione(
            libro=libro, cliente=Cliente(nome="Marco Bianchi")
        )
        sessione.add(prenotazione)
        sessione.commit()
        prenotazione.passa_a(StatoPrenotazione.ORDINATA)
        sessione.commit()
    # una sessione nuova legge dal database
    with Session(motore) as nuova:
        riletta = nuova.get(Prenotazione, 1)
        assert riletta is not None
        assert riletta.stato == StatoPrenotazione.ORDINATA
        assert riletta.cliente.nome == "Marco Bianchi"
