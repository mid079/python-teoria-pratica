# settimane.py: il giorno della settimana,
# e la settimana appena conclusa
from datetime import date

from capoverso.calendario import GIORNI, data_italiana
from capoverso.report import settimana_prima

for giorno in [
    date(2025, 12, 29),
    date(2025, 12, 31),
    date(2026, 1, 4),
]:
    lunedi, domenica = settimana_prima(giorno)
    print(
        f"{GIORNI[giorno.weekday()]:<10}{data_italiana(giorno):<20}"
        f"settimana prima: dal {data_italiana(lunedi)} "
        f"al {data_italiana(domenica)}"
    )
