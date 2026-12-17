# primo_grafico.py: una figura, un
# asse, una linea, salvata in un file
from matplotlib.figure import Figure

mesi = ["gen", "feb", "mar", "apr", "mag", "giu"]
copie = [139, 81, 113, 121, 131, 117]

figura = Figure()                          # il foglio
# il grafico vero e proprio, con i suoi assi
asse = figura.subplots()
# una linea: i mesi sull'asse x, le copie sull'asse y
asse.plot(mesi, copie)
asse.set_title("Copie vendute")
asse.set_ylabel("copie")
figura.savefig("primo_grafico.png")
print("Grafico salvato in primo_grafico.png")
