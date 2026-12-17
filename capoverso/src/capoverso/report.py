"""I report di Capoverso, calcolati con pandas a partire dal database."""
from datetime import date

import pandas as pd
from sqlalchemy import Engine

from capoverso.banco import FILE_DATABASE, euro
from capoverso.calendario import MESI, data_italiana
from capoverso.database import crea_motore

# Ogni riga venduta, con la data, il libro, l'editore, il genere e l'incasso in centesimi
DOMANDA_VENDITE = """
    SELECT vendita.data, libro.isbn, libro.titolo,
           editore.nome AS editore, genere.nome AS genere,
           rigavendita.copie, rigavendita.prezzo_centesimi * rigavendita.copie AS centesimi
    FROM rigavendita
    JOIN vendita ON rigavendita.vendita_id = vendita.id
    JOIN libro ON rigavendita.libro_isbn = libro.isbn
    JOIN editore ON libro.editore_id = editore.id
    JOIN genere ON libro.genere_id = genere.id
"""

DOMANDA_LIBRI = """
    SELECT libro.isbn, libro.titolo, editore.nome AS editore, libro.copie
    FROM libro JOIN editore ON libro.editore_id = editore.id
"""


def leggi_vendite(motore: Engine) -> pd.DataFrame:
    """Tutte le righe vendute, in una tabella, con le date come date di pandas."""
    return pd.read_sql(DOMANDA_VENDITE, motore, parse_dates=["data"])


def leggi_libri(motore: Engine) -> pd.DataFrame:
    """I libri del catalogo, con l'editore e le copie in negozio."""
    return pd.read_sql(DOMANDA_LIBRI, motore)


def del_mese(vendite: pd.DataFrame, mese: pd.Period) -> pd.DataFrame:
    """Solo le vendite del mese indicato."""
    del_periodo: pd.DataFrame = vendite[vendite["data"].dt.to_period("M") == mese]
    return del_periodo


def venduto_per(vendite: pd.DataFrame, colonna: str) -> pd.DataFrame:
    """Copie e incasso per ogni valore della colonna, dal più venduto; l'incasso in euro."""
    riassunto = vendite.groupby(colonna).agg(copie=("copie", "sum"), centesimi=("centesimi", "sum"))
    riassunto["incasso"] = riassunto["centesimi"] / 100      # i conti in centesimi, poi in euro
    return riassunto.drop(columns="centesimi").sort_values("incasso", ascending=False)


def venduto_per_mese(vendite: pd.DataFrame) -> pd.DataFrame:
    """Copie e incasso mese per mese, in ordine di tempo."""
    per_mese = vendite.assign(mese=vendite["data"].dt.to_period("M"))
    return venduto_per(per_mese, "mese").sort_index()


def libri_fermi(libri: pd.DataFrame, vendite: pd.DataFrame, dal: date) -> pd.DataFrame:
    """I libri in negozio che non vendono da dal in poi, con la data dell'ultima vendita."""
    ultime = vendite.groupby("isbn")["data"].max().rename("ultima_vendita").reset_index()
    tutti = libri.merge(ultime, on="isbn", how="left")       # anche i libri mai venduti
    fermi = tutti[(tutti["copie"] > 0) & ~(tutti["ultima_vendita"] >= pd.Timestamp(dal))]
    return fermi.sort_values(["editore", "titolo"])[["titolo", "editore", "copie", "ultima_vendita"]]


def tabella(riassunto: pd.DataFrame) -> str:
    """Una tabella di riassunto come testo, con gli incassi scritti all'italiana."""
    return riassunto.to_string(formatters={"incasso": lambda valore: euro(valore)})


def main() -> None:
    """Il report dell'ultimo mese con vendite: per editore, per genere, e i libri fermi."""
    motore = crea_motore(f"sqlite:///{FILE_DATABASE}")
    vendite = leggi_vendite(motore)
    if vendite.empty:
        print("Nel database non ci sono ancora vendite.")
        return
    mese = vendite["data"].max().to_period("M")          # l'ultimo mese con vendite
    del_periodo = del_mese(vendite, mese)
    print(f"Report di {MESI[mese.month - 1]} {mese.year}: {len(del_periodo)} righe vendute")
    print()
    print("Venduto per editore")
    print(tabella(venduto_per(del_periodo, "editore")))
    print()
    print("Venduto per genere")
    print(tabella(venduto_per(del_periodo, "genere")))
    print()
    dal = (mese - 2).start_time.date()                   # il primo giorno di due mesi prima
    print(f"Libri fermi dal {data_italiana(dal)}, da rendere all'editore")
    print(libri_fermi(leggi_libri(motore), vendite, dal).to_string(index=False))
