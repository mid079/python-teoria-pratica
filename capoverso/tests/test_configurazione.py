"""I test della configurazione: il file, il file locale e le variabili d'ambiente."""
from pathlib import Path

from capoverso.configurazione import FILE_CONFIGURAZIONE, carica_configurazione


def test_le_variabili_hanno_l_ultima_parola(tmp_path: Path) -> None:
    ambiente = {
        "CAPOVERSO_EMAIL_PASSWORD": "segreta",             # una chiave nuova
        "CAPOVERSO_EMAIL_PORTA": "587",                    # un numero, che resta un numero
        "CAPOVERSO_EMAIL_STARTTLS": "true",                # un sì o no
        "CAPOVERSO_NEGOZIO_GIORNI_PER_RITIRARE": "10",     # una chiave con i trattini bassi
        "CAPOVERSO_ALTRO_VALORE": "x",                     # una sezione che non c'è: ignorata
        "PATH": "/usr/bin",                                # non è di Capoverso: ignorata
    }
    configurazione = carica_configurazione(FILE_CONFIGURAZIONE, tmp_path / "manca.toml", ambiente)
    assert configurazione["email"]["password"] == "segreta"
    assert configurazione["email"]["porta"] == 587
    assert configurazione["email"]["starttls"] is True
    assert configurazione["negozio"]["giorni_per_ritirare"] == 10
    assert "altro" not in configurazione


def test_senza_variabili(tmp_path: Path) -> None:
    configurazione = carica_configurazione(FILE_CONFIGURAZIONE, tmp_path / "manca.toml", {})
    assert configurazione["sito"]["ambiente"] == "sviluppo"
    assert configurazione["email"]["porta"] == 8025
