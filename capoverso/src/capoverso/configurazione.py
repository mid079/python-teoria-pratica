"""La configurazione di Capoverso, letta da
file TOML, e il registro degli eventi."""
import logging
import os
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

CARTELLA = Path(__file__).parent
FILE_CONFIGURAZIONE = CARTELLA / "config.toml"
# segreti e scelte locali, fuori da git
FILE_LOCALE = CARTELLA / "config.local.toml"
PREFISSO = "CAPOVERSO_"  # le variabili d'ambiente di Capoverso


def carica_configurazione(
    percorso: Path = FILE_CONFIGURAZIONE,
    locale: Path = FILE_LOCALE,
    ambiente: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Legge la configurazione; il file locale e poi
    le variabili d'ambiente hanno l'ultima parola."""
    with open(percorso, "rb") as file:
        configurazione = tomllib.load(file)
    if locale.exists():
        with open(locale, "rb") as file:
            for sezione, valori in tomllib.load(file).items():
                configurazione.setdefault(sezione, {}).update(
                    valori
                )
    dall_ambiente(
        configurazione, os.environ if ambiente is None else ambiente
    )
    return configurazione


def converti(testo: str, attuale: Any) -> Any:
    """Il testo di una variabile d'ambiente,
    nel tipo del valore che sostituisce."""
    # prima di int: anche un bool è un int
    if isinstance(attuale, bool):
        return testo.lower() in ("1", "true", "si", "sì")
    if isinstance(attuale, int):
        return int(testo)
    return testo


def dall_ambiente(
    configurazione: dict[str, Any], ambiente: Mapping[str, str]
) -> None:
    """Le variabili CAPOVERSO_SEZIONE_CHIAVE prendono
    il posto dei valori della configurazione."""
    for nome, testo in ambiente.items():
        if not nome.startswith(PREFISSO):
            continue
        sezione, _, chiave = (
            nome.removeprefix(PREFISSO).lower().partition("_")
        )
        if sezione in configurazione and chiave:
            configurazione[sezione][chiave] = converti(
                testo, configurazione[sezione].get(chiave)
            )


def configura_log(configurazione: dict[str, Any]) -> None:
    """Prepara il registro: un file, il livello
    minimo e la forma di ogni riga.

    Senza un nome di file, o con un trattino, il registro va
    sull'uscita degli errori: sui server lo raccoglie la
    piattaforma che fa girare il programma.
    """
    forma = {
        "format": "%(asctime)s %(levelname)-8s "
                  "%(name)s: %(message)s",
        "datefmt": "%Y-%m-%d %H:%M:%S",
        "level": configurazione["log"]["livello"],
    }
    if configurazione["log"]["file"] in ("", "-"):
        logging.basicConfig(**forma)
        return
    file_log = Path(configurazione["log"]["file"])
    # crea la cartella, se manca
    file_log.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=file_log, encoding="utf-8", **forma
    )
