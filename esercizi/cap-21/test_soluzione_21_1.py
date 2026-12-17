# Soluzione 21.1: le variabili d'ambiente
# anche per i numeri con la virgola
from typing import Any

from capoverso.configurazione import converti


def converti_tutto(testo: str, attuale: Any) -> Any:
    """Come converti(), ma un valore con la
    virgola resta un numero con la virgola."""
    if isinstance(attuale, float):
        # accetta anche la virgola italiana
        return float(testo.replace(",", "."))
    return converti(testo, attuale)


def test_numeri_con_la_virgola() -> None:
    assert converti_tutto("0.05", 0.1) == 0.05
    assert converti_tutto("0,05", 0.1) == 0.05


def test_gli_altri_tipi_come_prima() -> None:
    assert converti_tutto("587", 25) == 587
    assert converti_tutto("sì", False) is True
    assert converti_tutto("testo", "altro") == "testo"
