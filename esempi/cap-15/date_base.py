# date_base.py: le date come oggetti, non come testi
from datetime import date

natale = date(2026, 12, 25)                       # anno, mese, giorno
print(natale)
print(natale.year, natale.month, natale.day)
print(natale.weekday())                           # 0 è lunedì, 6 è domenica

data = date.fromisoformat("2025-03-14")           # dal testo alla data
print(data < natale)                              # le date si confrontano
print(repr(data))
