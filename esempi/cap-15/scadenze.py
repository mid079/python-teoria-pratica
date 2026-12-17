# scadenze.py: le prenotazioni scadute,
# liberate con le funzioni di Capoverso
from datetime import date

from sqlmodel import Session

from capoverso.calendario import data_italiana
from capoverso.database import crea_motore, libera_scadute
from capoverso.modelli import (
    Cliente,
    Libro,
    Prenotazione,
    StatoPrenotazione,
)

sessione = Session(crea_motore("sqlite://"))
zeno = Libro(
    isbn="9788800000055",
    titolo="La coscienza di Zeno",
    anno=2017,
    prezzo_centesimi=1300,
    copie=0,
)
sessione.add_all(
    [
        Prenotazione(
            libro=zeno,
            cliente=Cliente(nome="Anna Rossi"),
            stato=StatoPrenotazione.ARRIVATA,
            data_stato=date(2026, 11, 28),
        ),
        Prenotazione(
            libro=zeno,
            cliente=Cliente(nome="Giulia Neri"),
            stato=StatoPrenotazione.ARRIVATA,
            data_stato=date(2026, 12, 9),
        ),
    ]
)
sessione.commit()

for giorno in [date(2026, 12, 13), date(2026, 12, 17)]:
    print(f"Il {data_italiana(giorno)}:")
    for prenotazione in libera_scadute(sessione, 15, giorno):
        print(f"  liberata: {prenotazione}")
