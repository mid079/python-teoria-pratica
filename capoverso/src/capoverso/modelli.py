"""I modelli di Capoverso: i libri, le vendite e i clienti."""
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
from typing import Any

from capoverso.errori import GiacenzaInsufficiente, TransizioneNonAmmessa

SCONTO_TESSERA = Decimal("5")            # la percentuale di sconto della tessera


def calcola_sconto(totale: Decimal, percentuale: Decimal = SCONTO_TESSERA) -> Decimal:
    """Lo sconto in euro sul totale, arrotondato al centesimo come alla cassa."""
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


@dataclass
class Libro:
    """Un libro del catalogo, con le copie presenti in negozio."""

    isbn: str
    titolo: str
    autore: str
    editore: str
    anno: int
    genere: str
    prezzo: Decimal
    copie: int = 0

    def __str__(self) -> str:
        return f"{self.titolo}, {self.autore} ({self.editore}, {self.anno})"

    @property
    def disponibile(self) -> bool:
        """True se in negozio c'è almeno una copia."""
        return self.copie > 0

    def vendi(self) -> None:
        """Toglie una copia; se il libro è esaurito solleva GiacenzaInsufficiente."""
        if not self.disponibile:
            raise GiacenzaInsufficiente(f"{self.titolo}: esaurito")
        self.copie -= 1

    @property
    def prezzo_tessera(self) -> Decimal:
        """Il prezzo per chi ha la tessera, con lo sconto già tolto."""
        return self.prezzo - calcola_sconto(self.prezzo)


@dataclass(frozen=True)
class RigaVendita:
    """Una riga dello scontrino: non cambia più, una volta scritta."""

    isbn: str
    titolo: str
    prezzo: Decimal


@dataclass
class Vendita:
    """Una vendita alla cassa: le righe dello scontrino e lo sconto."""

    righe: list[RigaVendita] = field(default_factory=list)
    sconto: Decimal = Decimal("0.00")

    def aggiungi(self, libro: Libro) -> None:
        """Aggiunge una riga con l'ISBN, il titolo e il prezzo del libro."""
        self.righe.append(RigaVendita(libro.isbn, libro.titolo, libro.prezzo))

    @property
    def totale(self) -> Decimal:
        """La somma dei prezzi delle righe."""
        totale = Decimal("0.00")
        for riga in self.righe:
            totale += riga.prezzo
        return totale

    @property
    def pagato(self) -> Decimal:
        """Quanto paga il cliente: il totale meno lo sconto."""
        return self.totale - self.sconto

    def come_dizionario(self) -> dict[str, Any]:
        """La vendita come dizionario di testi, pronta per il file JSON."""
        righe: list[dict[str, str]] = []
        for riga in self.righe:
            righe.append({"titolo": riga.titolo, "prezzo": str(riga.prezzo)})
        return {"righe": righe, "sconto": str(self.sconto), "pagato": str(self.pagato)}


@dataclass
class Cliente:
    """Un cliente della libreria; chi ha la tessera ha diritto allo sconto."""

    nome: str
    telefono: str = ""
    tessera: bool = False


class StatoPrenotazione(Enum):
    """Gli stati in cui può trovarsi una prenotazione."""

    RICHIESTA = "richiesta"
    ORDINATA = "ordinata"
    ARRIVATA = "arrivata"
    RITIRATA = "ritirata"
    ANNULLATA = "annullata"


# Per ogni stato, gli stati in cui una prenotazione può passare
TRANSIZIONI: dict[StatoPrenotazione, set[StatoPrenotazione]] = {
    StatoPrenotazione.RICHIESTA: {StatoPrenotazione.ORDINATA, StatoPrenotazione.ANNULLATA},
    StatoPrenotazione.ORDINATA: {StatoPrenotazione.ARRIVATA, StatoPrenotazione.ANNULLATA},
    StatoPrenotazione.ARRIVATA: {StatoPrenotazione.RITIRATA, StatoPrenotazione.ANNULLATA},
    StatoPrenotazione.RITIRATA: set(),
    StatoPrenotazione.ANNULLATA: set(),
}


@dataclass
class Prenotazione:
    """Un libro messo da parte, o da ordinare, per un cliente."""

    numero: int
    isbn: str
    titolo: str
    cliente: Cliente
    stato: StatoPrenotazione = StatoPrenotazione.RICHIESTA

    def __str__(self) -> str:
        return f"n. {self.numero}  {self.titolo} per {self.cliente.nome} ({self.stato.value})"

    @property
    def aperta(self) -> bool:
        """True finché la prenotazione non è ritirata o annullata."""
        return len(TRANSIZIONI[self.stato]) > 0

    def passa_a(self, nuovo_stato: StatoPrenotazione) -> None:
        """Cambia stato, se la regola lo permette; altrimenti solleva TransizioneNonAmmessa."""
        if nuovo_stato not in TRANSIZIONI[self.stato]:
            raise TransizioneNonAmmessa(
                f"una prenotazione {self.stato.value} non può diventare {nuovo_stato.value}"
            )
        self.stato = nuovo_stato
