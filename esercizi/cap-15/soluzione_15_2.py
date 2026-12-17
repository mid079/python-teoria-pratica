# Esercizio 15.2: la data con il giorno della settimana
from datetime import date

from capoverso.calendario import GIORNI, data_italiana


def data_completa(giorno):
    """Una data come giovedì 17 dicembre 2026."""
    return f"{GIORNI[giorno.weekday()]} {data_italiana(giorno)}"


print(data_completa(date(2026, 12, 17)))
print(data_completa(date(2026, 12, 25)))
print(data_completa(date(2027, 1, 1)))
