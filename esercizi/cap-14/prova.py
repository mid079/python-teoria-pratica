# prova.py: una sessione su un database in memoria
# con il catalogo di Capoverso, per gli esercizi
from sqlmodel import Session

from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import crea_motore, importa_catalogo


def apri_sessione():
    """Il catalogo del negozio in un database in
    memoria: il database vero non si tocca."""
    sessione = Session(crea_motore("sqlite://"))
    importa_catalogo(sessione, carica_catalogo(FILE_CATALOGO))
    return sessione
