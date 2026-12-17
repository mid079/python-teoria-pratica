"""I report di Capoverso, calcolati
con pandas a partire dal database."""
from datetime import date, timedelta

import pandas as pd
from sqlalchemy import Engine

from capoverso.banco import euro
from capoverso.calendario import data_italiana

# Ogni riga venduta, con la data, il libro,
# l'editore, il genere e l'incasso in centesimi
DOMANDA_VENDITE = """
    SELECT vendita.data, libro.isbn, libro.titolo,
           editore.nome AS editore, genere.nome AS genere,
           rigavendita.copie,
           rigavendita.prezzo_centesimi * rigavendita.copie
               AS centesimi
    FROM rigavendita
    JOIN vendita ON rigavendita.vendita_id = vendita.id
    JOIN libro ON rigavendita.libro_isbn = libro.isbn
    JOIN editore ON libro.editore_id = editore.id
    JOIN genere ON libro.genere_id = genere.id
"""

DOMANDA_LIBRI = """
    SELECT libro.isbn, libro.titolo, editore.nome AS editore,
           libro.copie
    FROM libro JOIN editore ON libro.editore_id = editore.id
"""


def leggi_vendite(motore: Engine) -> pd.DataFrame:
    """Tutte le righe vendute, in una tabella,
    con le date come date di pandas."""
    return pd.read_sql(
        DOMANDA_VENDITE, motore, parse_dates=["data"]
    )


def leggi_libri(motore: Engine) -> pd.DataFrame:
    """I libri del catalogo, con l'editore e le copie in negozio."""
    return pd.read_sql(DOMANDA_LIBRI, motore)


def del_mese(
    vendite: pd.DataFrame, mese: pd.Period
) -> pd.DataFrame:
    """Solo le vendite del mese indicato."""
    del_periodo: pd.DataFrame = vendite[
        vendite["data"].dt.to_period("M") == mese
    ]
    return del_periodo


def venduto_per(
    vendite: pd.DataFrame, colonna: str
) -> pd.DataFrame:
    """Copie e incasso per ogni valore della
    colonna, dal più venduto; l'incasso in euro."""
    riassunto = vendite.groupby(colonna).agg(
        copie=("copie", "sum"), centesimi=("centesimi", "sum")
    )
    # i conti in centesimi, poi in euro
    riassunto["incasso"] = riassunto["centesimi"] / 100
    return riassunto.drop(columns="centesimi").sort_values(
        "incasso", ascending=False
    )


def venduto_per_mese(vendite: pd.DataFrame) -> pd.DataFrame:
    """Copie e incasso mese per mese, in ordine di tempo."""
    per_mese = vendite.assign(
        mese=vendite["data"].dt.to_period("M")
    )
    return venduto_per(per_mese, "mese").sort_index()


def libri_fermi(
    libri: pd.DataFrame, vendite: pd.DataFrame, dal: date
) -> pd.DataFrame:
    """I libri in negozio che non vendono da dal
    in poi, con la data dell'ultima vendita."""
    ultime = (
        vendite.groupby("isbn")["data"]
        .max()
        .rename("ultima_vendita")
        .reset_index()
    )
    # anche i libri mai venduti
    tutti = libri.merge(ultime, on="isbn", how="left")
    fermi = tutti[
        (tutti["copie"] > 0)
        & ~(tutti["ultima_vendita"] >= pd.Timestamp(dal))
    ]
    return fermi.sort_values(["editore", "titolo"])[
        ["titolo", "editore", "copie", "ultima_vendita"]
    ]


def tabella(riassunto: pd.DataFrame) -> str:
    """Una tabella di riassunto come testo,
    con gli incassi scritti all'italiana."""
    return riassunto.to_string(
        formatters={"incasso": lambda valore: euro(valore)}
    )


def settimana_prima(giorno: date) -> tuple[date, date]:
    """Il lunedì e la domenica della settimana
    che precede quella del giorno indicato."""
    # weekday(): 0 è lunedì
    lunedi = giorno - timedelta(days=giorno.weekday() + 7)
    return lunedi, lunedi + timedelta(days=6)


def fra(vendite: pd.DataFrame, dal: date, al: date) -> pd.DataFrame:
    """Le vendite dal primo all'ultimo giorno
    indicato, tutti e due compresi."""
    nel_periodo: pd.DataFrame = vendite[
        vendite["data"].between(pd.Timestamp(dal), pd.Timestamp(al))
    ]
    return nel_periodo


def testo_report(
    titolo: str,
    periodo: pd.DataFrame,
    fermi: pd.DataFrame,
    dal_fermi: date,
) -> str:
    """Il report come testo: il riassunto del periodo,
    per editore e per genere, e i libri fermi."""
    righe = [titolo, ""]
    if periodo.empty:
        righe.append("Nessuna vendita nel periodo.")
    else:
        incasso = euro(periodo["centesimi"].sum() / 100)
        righe += [
            f"{len(periodo)} righe vendute, "
            f"{periodo['copie'].sum()} copie, "
            f"incasso {incasso} euro",
            "",
            "Venduto per editore",
            tabella(venduto_per(periodo, "editore")),
            "",
            "Venduto per genere",
            tabella(venduto_per(periodo, "genere")),
        ]
    righe += [
        "",
        f"Libri fermi dal {data_italiana(dal_fermi)}, "
        "da rendere all'editore",
    ]
    righe.append(
        fermi.to_string(index=False)
        if not fermi.empty
        else "Nessuno."
    )
    return "\n".join(righe)
