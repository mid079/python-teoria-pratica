# dal_database.py: le vendite di Capoverso
# in un DataFrame, lette dal database
from sqlmodel import Session

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_storico,
)
from capoverso.report import leggi_vendite
from capoverso.statistiche import FILE_STORICO

# Un database in memoria con il catalogo e lo
# storico: quello del negozio non si tocca
motore = crea_motore("sqlite://")
with Session(motore) as sessione:
    importa_catalogo(sessione, carica_catalogo(FILE_CATALOGO))
    importa_storico(sessione, FILE_STORICO)

vendite = leggi_vendite(motore)
print(vendite.shape)                              # righe e colonne
# le prime cinque righe
print(
    vendite[
        ["data", "titolo", "genere", "copie", "centesimi"]
    ].head()
)
print()

# La classifica del capitolo 11, in una riga
print(
    vendite.groupby("titolo")["copie"]
    .sum()
    .sort_values(ascending=False)
    .head(3)
)
