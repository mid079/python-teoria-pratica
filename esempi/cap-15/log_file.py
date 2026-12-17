# log_file.py: il registro in un file, con l'ora di ogni messaggio
import logging

logging.basicConfig(
    filename="prova.log",
    encoding="utf-8",
    level=logging.INFO,
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger("prova")

log.info("Vendita n. 1 registrata")
try:
    prezzo = int("12,50")
except ValueError:
    log.exception("Prezzo non valido")           # scrive anche il traceback
print("Fatto: il registro è nel file prova.log")
