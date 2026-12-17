"""I grafici di Capoverso, disegnati con
matplotlib a partire dalle tabelle del report."""
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

from capoverso.banco import euro
from capoverso.calendario import MESI

FILE_STILE = Path(__file__).parent / "capoverso.mplstyle"
# una trama diversa per ogni serie: si legge anche in grigio
TRAME = ["", "///", "..."]


def nome_corto(mese: pd.Period) -> str:
    """Il nome del mese in tre lettere, come «gen» o «dic»."""
    return MESI[mese.month - 1][:3]


def grafico_incasso(per_mese: pd.DataFrame, anno: int) -> Figure:
    """Una linea con l'incasso di ogni mese, e il
    mese migliore segnato con il suo valore."""
    figura = Figure(layout="constrained")
    asse = figura.subplots()
    mesi = [nome_corto(mese) for mese in per_mese.index]
    asse.plot(mesi, per_mese["incasso"], marker="o")
    migliore = per_mese["incasso"].idxmax()
    posizione = per_mese.index.get_loc(migliore)
    asse.annotate(
        f"{euro(per_mese['incasso'].max())} euro",
        (posizione, per_mese["incasso"].max()),
        xytext=(8, 4),
        textcoords="offset points",
        ha="left",
    )
    asse.set_title(f"Incasso mese per mese, {anno}")
    asse.set_ylabel("euro")
    # l'asse parte da zero, con un po' d'aria
    asse.set_ylim(0, per_mese["incasso"].max() * 1.15)
    return figura


def grafico_generi(vendite: pd.DataFrame) -> Figure:
    """Barre affiancate: le copie di ogni
    genere, trimestre per trimestre."""
    trimestri = vendite["data"].dt.quarter
    tabella = (
        vendite.groupby([trimestri, "genere"])["copie"]
        .sum()
        .unstack(fill_value=0)
    )
    figura = Figure(layout="constrained")
    asse = figura.subplots()
    # le barre di un trimestre stanno in 0,8
    larghezza = 0.8 / len(tabella.columns)
    for numero, genere in enumerate(tabella.columns):
        posizioni = [
            trimestre - 1 + numero * larghezza
            for trimestre in tabella.index
        ]
        barre = asse.bar(
            posizioni,
            tabella[genere],
            width=larghezza,
            label=genere,
            hatch=TRAME[numero % len(TRAME)],
        )
        # il numero sopra ogni barra
        asse.bar_label(barre, padding=2, fontsize=8)
    asse.set_xticks(
        [
            trimestre - 1 + 0.4 - larghezza / 2
            for trimestre in tabella.index
        ],
        [f"{trimestre}° trimestre" for trimestre in tabella.index],
    )
    asse.set_title("Copie vendute per genere")
    asse.set_ylabel("copie")
    asse.legend(loc="upper left", ncols=len(tabella.columns))
    # spazio per i numeri e la legenda
    asse.set_ylim(0, tabella.to_numpy().max() * 1.25)
    return figura


def grafico_classifica(vendite: pd.DataFrame) -> Figure:
    """Barre orizzontali: le copie di ogni
    titolo, dal più venduto in alto."""
    copie = vendite.groupby("titolo")["copie"].sum().sort_values()
    figura = Figure(figsize=(6.4, 3.2), layout="constrained")
    asse = figura.subplots()
    barre = asse.barh(copie.index, copie, color="#808080")
    asse.bar_label(barre, padding=3)
    asse.set_title("I libri più venduti dell'anno")
    asse.grid(False)  # i numeri sulle barre bastano
    asse.spines["bottom"].set_visible(False)
    asse.tick_params(bottom=False, labelbottom=False)
    return figura
