# primo_excel.py: una tabella di pandas in un file Excel, e ritorno
import pandas as pd

libri = pd.DataFrame({
    "titolo": ["I promessi sposi", "Cuore", "Myricae"],
    "copie": [3, 4, 3],
    "prezzo": [12.50, 9.50, 7.50],
})
libri.to_excel("libri.xlsx", sheet_name="Catalogo", index=False)

riletti = pd.read_excel("libri.xlsx", sheet_name="Catalogo")
print(riletti)
print(riletti.dtypes)
