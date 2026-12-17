# fig_19_2.py: la figura 19.2, il grafico di
# primo_grafico.py con l'aspetto di partenza,
# salvato a 300 punti per pollice e in scala di grigi per la stampa
from io import BytesIO

from matplotlib.figure import Figure
from PIL import Image

mesi = ["gen", "feb", "mar", "apr", "mag", "giu"]
copie = [139, 81, 113, 121, 131, 117]

figura = Figure()
asse = figura.subplots()
asse.plot(mesi, copie)
asse.set_title("Copie vendute")
asse.set_ylabel("copie")
memoria = BytesIO()
figura.savefig(memoria, dpi=300)
Image.open(memoria).convert("L").save("fig-19-2-primo-grafico.png")
