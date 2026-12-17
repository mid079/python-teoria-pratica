# log_base.py: i messaggi del registro e i loro livelli
import logging

logging.basicConfig(
    level=logging.INFO, format="%(levelname)s %(name)s: %(message)s"
)
log = logging.getLogger("prova")

# sotto INFO: non compare
log.debug("Un dettaglio per chi cerca un errore")
log.info("Il banco è aperto")
log.warning("Cuore: restano due copie")
log.error("Il file del catalogo non si apre")
