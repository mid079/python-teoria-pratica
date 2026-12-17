# Soluzione 15.4: il livello del
# registro scelto dalla configurazione
import logging
import tomllib
from pathlib import Path

with open(Path(__file__).parent / "config.toml", "rb") as file:
    configurazione = tomllib.load(file)

logging.basicConfig(level=configurazione["log"]["livello"],
                    format="%(levelname)s: %(message)s")
log = logging.getLogger("esercizio")
log.debug("Dettaglio")
log.info("Informazione")
log.warning("Avviso")
log.error("Errore")
