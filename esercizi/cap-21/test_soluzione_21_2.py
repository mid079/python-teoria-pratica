# Soluzione 21.2: l'indirizzo del database, deciso in un posto solo
from pathlib import Path
from typing import Any

from capoverso.banco import FILE_DATABASE


def indirizzo_database(configurazione: dict[str, Any]) -> str:
    """L'indirizzo per crea_motore(): il file della
    configurazione o, se manca, quello del pacchetto."""
    percorso = configurazione["sito"]["database"] or FILE_DATABASE
    return f"sqlite:///{percorso}"


def test_senza_percorso() -> None:
    assert (
        indirizzo_database({"sito": {"database": ""}})
        == f"sqlite:///{FILE_DATABASE}"
    )


def test_con_percorso(tmp_path: Path) -> None:
    file = tmp_path / "negozio.db"
    assert (
        indirizzo_database({"sito": {"database": str(file)}})
        == f"sqlite:///{file}"
    )
