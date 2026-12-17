# Soluzione 20.2: la settimana in corso,
# dal lunedì fino al giorno indicato
from datetime import date, timedelta

from capoverso.calendario import data_italiana


def settimana_in_corso(giorno: date) -> tuple[date, date]:
    """Il lunedì della settimana del giorno, e il giorno stesso."""
    return giorno - timedelta(days=giorno.weekday()), giorno


for giorno in [
    date(2025, 12, 29),
    date(2025, 12, 31),
    date(2026, 1, 4),
]:
    lunedi, fino_a = settimana_in_corso(giorno)
    print(f"dal {data_italiana(lunedi)} al {data_italiana(fino_a)}")
