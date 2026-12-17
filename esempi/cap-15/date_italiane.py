# date_italiane.py: i nomi dei mesi, in italiano
from datetime import date

natale = date(2026, 12, 25)
# il nome del mese dipende dal computer
print(natale.strftime("%d %B %Y"))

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


def data_italiana(giorno):
    """Una data scritta per esteso, come 25 dicembre 2026."""
    return f"{giorno.day} {MESI[giorno.month - 1]} {giorno.year}"


print(data_italiana(natale))
print(data_italiana(date(2027, 1, 4)))
