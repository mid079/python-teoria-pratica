"""La configurazione di Capoverso, letta da file TOML, e il registro degli eventi."""
import logging
import tomllib
from pathlib import Path
from typing import Any

CARTELLA = Path(__file__).parent
FILE_CONFIGURAZIONE = CARTELLA / "config.toml"
FILE_LOCALE = CARTELLA / "config.local.toml"        # segreti e scelte locali, fuori da git


def carica_configurazione(
    percorso: Path = FILE_CONFIGURAZIONE, locale: Path = FILE_LOCALE
) -> dict[str, Any]:
    """Legge la configurazione; i valori del file locale, se c'è, prendono il posto degli altri."""
    with open(percorso, "rb") as file:
        configurazione = tomllib.load(file)
    if locale.exists():
        with open(locale, "rb") as file:
            for sezione, valori in tomllib.load(file).items():
                configurazione.setdefault(sezione, {}).update(valori)
    return configurazione


def configura_log(configurazione: dict[str, Any]) -> None:
    """Prepara il registro: un file, il livello minimo e la forma di ogni riga."""
    file_log = Path(configurazione["log"]["file"])
    file_log.parent.mkdir(parents=True, exist_ok=True)      # crea la cartella, se manca
    logging.basicConfig(
        filename=file_log,
        encoding="utf-8",
        level=configurazione["log"]["livello"],
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
