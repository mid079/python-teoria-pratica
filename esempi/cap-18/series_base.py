# series_base.py: una colonna di valori, con un'etichetta per ciascuno
import pandas as pd

copie = pd.Series([320, 261, 206, 64], index=["I promessi sposi", "Pinocchio", "Cuore", "Myricae"])
print(copie)
print()
print(copie["Cuore"])                             # un valore, per etichetta
print(copie.sum(), copie.mean())                  # un calcolo su tutta la colonna
print(copie[copie > 200].index.tolist())          # solo i valori che rispettano una condizione
