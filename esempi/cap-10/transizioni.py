# Le transizioni ammesse: un dizionario
# dice da ogni stato a quali si può passare
from dataclasses import dataclass
from enum import Enum


class StatoPrenotazione(Enum):
    RICHIESTA = "richiesta"
    ORDINATA = "ordinata"
    ARRIVATA = "arrivata"
    RITIRATA = "ritirata"
    ANNULLATA = "annullata"


TRANSIZIONI = {
    StatoPrenotazione.RICHIESTA: {
        StatoPrenotazione.ORDINATA,
        StatoPrenotazione.ANNULLATA,
    },
    StatoPrenotazione.ORDINATA: {
        StatoPrenotazione.ARRIVATA,
        StatoPrenotazione.ANNULLATA,
    },
    StatoPrenotazione.ARRIVATA: {
        StatoPrenotazione.RITIRATA,
        StatoPrenotazione.ANNULLATA,
    },
    StatoPrenotazione.RITIRATA: set(),
    StatoPrenotazione.ANNULLATA: set(),
}


@dataclass
class Prenotazione:
    titolo: str
    stato: StatoPrenotazione = StatoPrenotazione.RICHIESTA

    def passa_a(self, nuovo_stato):
        """Cambia stato, se la regola lo permette."""
        if nuovo_stato not in TRANSIZIONI[self.stato]:
            raise ValueError(
                f"{self.stato.value} -> "
                f"{nuovo_stato.value} non ammesso"
            )
        self.stato = nuovo_stato


prenotazione = Prenotazione("La coscienza di Zeno")
for nuovo in [
    StatoPrenotazione.ORDINATA,
    StatoPrenotazione.RITIRATA,
    StatoPrenotazione.ARRIVATA,
]:
    try:
        prenotazione.passa_a(nuovo)
        print(f"Ora è {prenotazione.stato.value}")
    except ValueError as errore:
        print(f"Rifiutato: {errore}")
