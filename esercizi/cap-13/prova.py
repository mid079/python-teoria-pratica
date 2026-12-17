# prova.py: un database in memoria con il catalogo e lo storico di Capoverso, per gli esercizi
from capoverso.banco import FILE_CATALOGO
from capoverso.catalogo import carica_catalogo
from capoverso.database import connetti, importa_catalogo, importa_storico
from capoverso.statistiche import FILE_STORICO


def apri_database():
    """Lo stesso contenuto di uv run importa-dati, ma in memoria: il database vero non si tocca."""
    connessione = connetti(":memory:")
    importa_catalogo(connessione, carica_catalogo(FILE_CATALOGO))
    importa_storico(connessione, FILE_STORICO)
    return connessione
