# Soluzione 19.1: l'incasso di ogni editore,
# mese per mese, tre linee in un grafico
import matplotlib.style
from matplotlib.figure import Figure

from capoverso.grafici import FILE_STILE, nome_corto
from capoverso.report import leggi_vendite
from prova import apri_motore

matplotlib.style.use(FILE_STILE)
vendite = leggi_vendite(apri_motore())
vendite["mese"] = vendite["data"].dt.to_period("M")
# Una riga per mese, una colonna per editore, in euro
tabella = (
    vendite.groupby(["mese", "editore"])["centesimi"]
    .sum()
    .unstack()
    / 100
)

figura = Figure(layout="constrained")
asse = figura.subplots()
mesi = [nome_corto(mese) for mese in tabella.index]
# un segno diverso per linea
for editore, segno in zip(tabella.columns, ["o", "s", "^"]):
    asse.plot(mesi, tabella[editore], marker=segno, label=editore)
asse.set_title("Incasso per editore, 2025")
asse.set_ylabel("euro")
# spazio per la legenda
asse.set_ylim(0, tabella.to_numpy().max() * 1.25)
asse.legend(loc="upper center", ncols=3)
figura.savefig("editori.png")
print("Grafico salvato in editori.png")
