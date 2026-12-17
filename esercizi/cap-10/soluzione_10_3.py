# Soluzione 10.3: gli stati di un ordine al
# distributore, con le transizioni ammesse
from dataclasses import dataclass
from enum import Enum


class StatoOrdine(Enum):
    BOZZA = "bozza"
    INVIATO = "inviato"
    CONSEGNATO = "consegnato"


TRANSIZIONI = {
    StatoOrdine.BOZZA: {StatoOrdine.INVIATO},
    StatoOrdine.INVIATO: {StatoOrdine.CONSEGNATO},
    StatoOrdine.CONSEGNATO: set(),
}


@dataclass
class Ordine:
    distributore: str
    stato: StatoOrdine = StatoOrdine.BOZZA

    def passa_a(self, nuovo_stato):
        if nuovo_stato not in TRANSIZIONI[self.stato]:
            raise ValueError(
                f"un ordine {self.stato.value} non "
                f"può diventare {nuovo_stato.value}"
            )
        self.stato = nuovo_stato


ordine = Ordine("Libri del Nord")
for nuovo in [
    StatoOrdine.CONSEGNATO,
    StatoOrdine.INVIATO,
    StatoOrdine.CONSEGNATO,
]:
    try:
        ordine.passa_a(nuovo)
        print(f"Ordine {ordine.stato.value}")
    except ValueError as errore:
        print(f"Errore: {errore}")
