# Esercizio 18.2: le copie vendute per giorno della settimana
from capoverso.calendario import GIORNI
from capoverso.report import leggi_vendite
from prova import apri_motore

vendite = leggi_vendite(apri_motore())
per_giorno = vendite.groupby(vendite["data"].dt.day_of_week)["copie"].sum()   # 0 è lunedì
for numero, copie in per_giorno.items():
    print(f"{GIORNI[numero]:<10}{copie:>5}")
