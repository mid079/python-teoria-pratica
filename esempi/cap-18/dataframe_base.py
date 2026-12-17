# dataframe_base.py: una tabella, fatta di colonne
import pandas as pd

libri = pd.DataFrame(
    {
        "titolo": [
            "I promessi sposi",
            "I Malavoglia",
            "Cuore",
            "Myricae",
        ],
        "genere": ["romanzo", "romanzo", "ragazzi", "poesia"],
        "prezzo": [12.50, 10.50, 9.50, 7.50],
        "copie": [3, 0, 4, 3],
    }
)
print(libri)
print()
print(libri["titolo"].tolist())  # una colonna è una Series
# una colonna nuova, calcolata
libri["valore"] = libri["prezzo"] * libri["copie"]
# righe e colonne scelte
print(libri[libri["copie"] > 0][["titolo", "valore"]])
