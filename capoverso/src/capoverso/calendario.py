"""Il calendario di Capoverso: il giorno di
oggi a Roma e le date scritte in italiano."""
from datetime import date, datetime
from zoneinfo import ZoneInfo

FUSO_ORARIO = ZoneInfo("Europe/Rome")  # il fuso orario del negozio

MESI = (
    "gennaio",
    "febbraio",
    "marzo",
    "aprile",
    "maggio",
    "giugno",
    "luglio",
    "agosto",
    "settembre",
    "ottobre",
    "novembre",
    "dicembre",
)
GIORNI = (
    "lunedì",
    "martedì",
    "mercoledì",
    "giovedì",
    "venerdì",
    "sabato",
    "domenica",
)


def oggi() -> date:
    """La data di oggi in negozio, qualunque
    sia il fuso orario del computer."""
    return datetime.now(FUSO_ORARIO).date()


def data_italiana(giorno: date) -> str:
    """Una data scritta per esteso, come 17 dicembre 2026."""
    return f"{giorno.day} {MESI[giorno.month - 1]} {giorno.year}"
