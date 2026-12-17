# con_stile.py: lo stesso grafico, con lo stile di Capoverso
import matplotlib.style
from matplotlib.figure import Figure

from capoverso.grafici import FILE_STILE

matplotlib.style.use(FILE_STILE)           # da qui in poi, ogni figura usa lo stile

mesi = ["gen", "feb", "mar", "apr", "mag", "giu"]
copie = [139, 81, 113, 121, 131, 117]

figura = Figure(layout="constrained")      # lo spazio fra le parti si sistema da solo
asse = figura.subplots()
asse.plot(mesi, copie, marker="o")         # un punto su ogni mese
asse.set_title("Copie vendute")
asse.set_ylabel("copie")
asse.set_ylim(0, 160)                      # l'asse delle copie parte da zero
figura.savefig("con_stile.png")
print("Grafico salvato in con_stile.png")
