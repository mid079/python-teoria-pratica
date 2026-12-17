# prova.py: un database in memoria con il
# catalogo e lo storico, per gli esercizi
from sqlmodel import Session

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_storico,
)
from capoverso.statistiche import FILE_STORICO


def apri_motore():
    motore = crea_motore("sqlite://")
    with Session(motore) as sessione:
        importa_catalogo(sessione, carica_catalogo(FILE_CATALOGO))
        importa_storico(sessione, FILE_STORICO)
    return motore
