"""I test del calendario e della configurazione."""
from datetime import date
from pathlib import Path

import pytest

from capoverso.calendario import data_italiana, oggi
from capoverso.configurazione import carica_configurazione


@pytest.mark.parametrize(("giorno", "attesa"), [
    (date(2026, 12, 17), "17 dicembre 2026"),
    (date(2027, 1, 1), "1 gennaio 2027"),
    (date(2025, 8, 15), "15 agosto 2025"),
])
def test_data_italiana(giorno: date, attesa: str) -> None:
    assert data_italiana(giorno) == attesa


def test_oggi_e_una_data() -> None:
    assert isinstance(oggi(), date)


def test_configurazione_con_file_locale(tmp_path: Path) -> None:
    percorso = tmp_path / "config.toml"
    percorso.write_text(
        '[negozio]\nnome = "Capoverso"\ngiorni_per_ritirare = 15\n',
        encoding="utf-8",
    )
    locale = tmp_path / "config.local.toml"
    locale.write_text(
        "[negozio]\ngiorni_per_ritirare = 10\n", encoding="utf-8"
    )
    configurazione = carica_configurazione(percorso, locale)
    assert configurazione["negozio"] == {
        "nome": "Capoverso",
        "giorni_per_ritirare": 10,
    }


def test_configurazione_del_progetto() -> None:
    configurazione = carica_configurazione()
    assert configurazione["negozio"]["giorni_per_ritirare"] == 15
