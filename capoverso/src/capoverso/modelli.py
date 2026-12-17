"""I modelli di Capoverso: le tabelle
del database, come classi Python."""
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from enum import Enum

from sqlmodel import Field, Relationship, SQLModel

from capoverso.calendario import data_italiana, oggi
from capoverso.errori import (
    GiacenzaInsufficiente,
    TransizioneNonAmmessa,
)

# la percentuale di sconto della tessera
SCONTO_TESSERA = Decimal("5")


def calcola_sconto(
    totale: Decimal, percentuale: Decimal = SCONTO_TESSERA
) -> Decimal:
    """Lo sconto in euro sul totale, arrotondato
    al centesimo come alla cassa."""
    sconto = totale * percentuale / 100
    return sconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def in_centesimi(importo: Decimal) -> int:
    """Un importo in euro, come numero intero
    di centesimi: 12.50 diventa 1250."""
    return int(importo * 100)


def da_centesimi(centesimi: int) -> Decimal:
    """Un numero di centesimi, di nuovo in
    euro: 1250 diventa Decimal('12.50')."""
    return (Decimal(centesimi) / 100).quantize(Decimal("0.01"))


class Editore(SQLModel, table=True):
    """Una casa editrice, con i suoi libri."""

    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(unique=True)
    libri: list["Libro"] = Relationship(back_populates="editore")


class Genere(SQLModel, table=True):
    """Un genere del catalogo: romanzo, ragazzi, poesia."""

    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(unique=True)
    libri: list["Libro"] = Relationship(back_populates="genere")


class LibroAutore(SQLModel, table=True):
    """Il collegamento fra un libro e uno dei suoi autori."""

    libro_isbn: str = Field(
        foreign_key="libro.isbn", primary_key=True
    )
    autore_id: int = Field(
        foreign_key="autore.id", primary_key=True
    )


class Autore(SQLModel, table=True):
    """Un autore, con i libri che ha scritto."""

    id: int | None = Field(default=None, primary_key=True)
    nome: str = Field(unique=True)
    libri: list["Libro"] = Relationship(
        back_populates="autori", link_model=LibroAutore
    )


class Libro(SQLModel, table=True):
    """Un libro del catalogo, con le copie presenti in negozio."""

    isbn: str = Field(primary_key=True)
    titolo: str
    anno: int
    prezzo_centesimi: int
    copie: int = 0
    editore_id: int | None = Field(
        default=None, foreign_key="editore.id"
    )
    genere_id: int | None = Field(
        default=None, foreign_key="genere.id"
    )

    editore: Editore | None = Relationship(back_populates="libri")
    genere: Genere | None = Relationship(back_populates="libri")
    autori: list[Autore] = Relationship(
        back_populates="libri", link_model=LibroAutore
    )

    def __str__(self) -> str:
        nomi = ", ".join(autore.nome for autore in self.autori)
        editore = (
            self.editore.nome
            if self.editore
            else "editore sconosciuto"
        )
        return f"{self.titolo}, {nomi} ({editore}, {self.anno})"

    @property
    def prezzo(self) -> Decimal:
        """Il prezzo in euro."""
        return da_centesimi(self.prezzo_centesimi)

    @property
    def disponibile(self) -> bool:
        """True se in negozio c'è almeno una copia."""
        return self.copie > 0

    @property
    def prezzo_tessera(self) -> Decimal:
        """Il prezzo per chi ha la tessera,
        con lo sconto già tolto."""
        return self.prezzo - calcola_sconto(self.prezzo)


class RigaVendita(SQLModel, table=True):
    """Una riga dello scontrino: un libro,
    le copie e il prezzo pagato."""

    id: int | None = Field(default=None, primary_key=True)
    vendita_id: int | None = Field(
        default=None, foreign_key="vendita.id"
    )
    libro_isbn: str | None = Field(
        default=None, foreign_key="libro.isbn"
    )
    copie: int = 1
    prezzo_centesimi: int

    vendita: "Vendita" = Relationship(back_populates="righe")
    libro: Libro = Relationship()

    @property
    def prezzo(self) -> Decimal:
        """Il prezzo della riga in euro: il
        prezzo di una copia per le copie."""
        return da_centesimi(self.prezzo_centesimi * self.copie)


class Vendita(SQLModel, table=True):
    """Una vendita alla cassa: le righe
    dello scontrino e lo sconto."""

    id: int | None = Field(default=None, primary_key=True)
    data: date = Field(default_factory=oggi)
    sconto_centesimi: int = 0
    righe: list[RigaVendita] = Relationship(
        back_populates="vendita"
    )

    def aggiungi(self, libro: Libro) -> None:
        """Aggiunge una copia del libro, se in negozio
        ce n'è ancora una per questo scontrino."""
        nel_carrello = 0
        for riga in self.righe:
            if riga.libro.isbn == libro.isbn:
                nel_carrello += riga.copie
        if nel_carrello >= libro.copie:
            raise GiacenzaInsufficiente(f"{libro.titolo}: esaurito")
        self.righe.append(
            RigaVendita(
                libro=libro, prezzo_centesimi=libro.prezzo_centesimi
            )
        )

    @property
    def totale(self) -> Decimal:
        """La somma dei prezzi delle righe."""
        totale = Decimal("0.00")
        for riga in self.righe:
            totale += riga.prezzo
        return totale

    @property
    def sconto(self) -> Decimal:
        """Lo sconto in euro."""
        return da_centesimi(self.sconto_centesimi)

    @property
    def pagato(self) -> Decimal:
        """Quanto paga il cliente: il totale meno lo sconto."""
        return self.totale - self.sconto


class Cliente(SQLModel, table=True):
    """Un cliente della libreria; chi ha
    la tessera ha diritto allo sconto."""

    id: int | None = Field(default=None, primary_key=True)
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


class Prenotazione(SQLModel, table=True):
    """Un libro messo da parte, o da ordinare, per un cliente."""

    numero: int | None = Field(default=None, primary_key=True)
    libro_isbn: str | None = Field(
        default=None, foreign_key="libro.isbn"
    )
    cliente_id: int | None = Field(
        default=None, foreign_key="cliente.id"
    )
    stato: StatoPrenotazione = StatoPrenotazione.RICHIESTA
    # il giorno dell'ultimo cambio di stato
    data_stato: date = Field(default_factory=oggi)

    libro: Libro = Relationship()
    cliente: Cliente = Relationship()

    def __str__(self) -> str:
        return (
            f"n. {self.numero}  {self.libro.titolo} "
            f"per {self.cliente.nome} "
            f"({self.stato.value} il "
            f"{data_italiana(self.data_stato)})"
        )

    @property
    def aperta(self) -> bool:
        """True finché la prenotazione
        non è ritirata o annullata."""
        return len(TRANSIZIONI[self.stato]) > 0

    def passa_a(
        self,
        nuovo_stato: StatoPrenotazione,
        giorno: date | None = None,
    ) -> None:
        """Cambia stato, se la regola lo permette, e ricorda
        il giorno del cambio (oggi, se non è detto)."""
        if nuovo_stato not in TRANSIZIONI[self.stato]:
            raise TransizioneNonAmmessa(
                f"una prenotazione {self.stato.value} "
                f"non può diventare {nuovo_stato.value}"
            )
        self.stato = nuovo_stato
        self.data_stato = giorno if giorno is not None else oggi()

    def scadenza(self, giorni_per_ritirare: int) -> date | None:
        """L'ultimo giorno per ritirare un libro
        arrivato; None se il libro non è arrivato."""
        if self.stato != StatoPrenotazione.ARRIVATA:
            return None
        return self.data_stato + timedelta(days=giorni_per_ritirare)
