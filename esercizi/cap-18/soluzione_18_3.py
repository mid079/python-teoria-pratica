# Soluzione 18.3: il valore delle copie in negozio, per editore
import pandas as pd

from capoverso.banco import euro
from prova import apri_motore

libri = pd.read_sql(
    """
    SELECT editore.nome AS editore, libro.copie,
           libro.prezzo_centesimi
    FROM libro JOIN editore ON libro.editore_id = editore.id
""",
    apri_motore(),
)
libri["valore"] = libri["copie"] * libri["prezzo_centesimi"]
valore = (
    libri.groupby("editore")["valore"]
    .sum()
    .sort_values(ascending=False)
    / 100
)
for editore, euro_valore in valore.items():
    print(f"{editore:<20}{euro(euro_valore):>10}")
