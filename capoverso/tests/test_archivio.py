"""I test dell'archivio: le prenotazioni salvate e rilette."""
from pathlib import Path

from capoverso.archivio import carica_prenotazioni, salva_prenotazioni
from capoverso.modelli import Cliente, Prenotazione, StatoPrenotazione


def test_nessun_file_nessuna_prenotazione(tmp_path: Path) -> None:
    assert carica_prenotazioni(tmp_path / "prenotazioni.json") == []


def test_prenotazioni_salvate_e_rilette(tmp_path: Path) -> None:
    percorso = tmp_path / "prenotazioni.json"
    prenotazioni = [
        Prenotazione(1, "9788800000055", "La coscienza di Zeno", Cliente("Anna Rossi", "333 1234567")),
        Prenotazione(2, "9788800000031", "I Malavoglia", Cliente("Marco Bianchi"),
                     StatoPrenotazione.ORDINATA),
    ]
    salva_prenotazioni(prenotazioni, percorso)
    assert carica_prenotazioni(percorso) == prenotazioni
