# timedelta_base.py: la distanza fra due date, e le date spostate di qualche giorno
from datetime import date, timedelta

arrivo = date(2026, 12, 20)
scadenza = arrivo + timedelta(days=15)            # quindici giorni dopo
print(scadenza)

differenza = date(2026, 12, 25) - date(2026, 12, 17)
print(differenza)
print(differenza.days)

print(date(2027, 3, 1) - timedelta(days=1))       # il giorno prima del primo marzo
