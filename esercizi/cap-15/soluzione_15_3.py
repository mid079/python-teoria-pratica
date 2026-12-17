# Soluzione 15.3: tutti i giorni di un anno, con date e timedelta
from datetime import date, timedelta

giorno = date(2025, 1, 1)
giorni = 0
domeniche = 0
while giorno.year == 2025:
    giorni += 1
    if giorno.weekday() == 6:
        domeniche += 1
    giorno += timedelta(days=1)                   # il giorno dopo, anche a fine mese
print(f"Giorni del 2025: {giorni}, di cui domeniche: {domeniche}")
print(f"Ultimo giorno visitato: {giorno - timedelta(days=1)}")
