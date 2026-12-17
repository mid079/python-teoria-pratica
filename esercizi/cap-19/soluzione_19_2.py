# Soluzione 19.2: le copie per giorno della settimana, in barre
import matplotlib.style
from matplotlib.figure import Figure

from capoverso.calendario import GIORNI
from capoverso.grafici import FILE_STILE
from capoverso.report import leggi_vendite
from prova import apri_motore

matplotlib.style.use(FILE_STILE)
vendite = leggi_vendite(apri_motore())
per_giorno = vendite.groupby(vendite["data"].dt.day_of_week)[
    "copie"
].sum()

figura = Figure(layout="constrained")
asse = figura.subplots()
barre = asse.bar(
    [GIORNI[numero][:3] for numero in per_giorno.index],
    per_giorno,
    color="#808080",
)
asse.bar_label(barre, padding=2)
asse.set_title("Copie vendute per giorno della settimana, 2025")
asse.set_ylabel("copie")
figura.savefig("giorni.png")
print("Grafico salvato in giorni.png")
