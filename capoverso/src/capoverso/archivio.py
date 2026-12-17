"""L'archivio di Capoverso: le vendite e le prenotazioni, conservate in file JSON."""
import json
from pathlib import Path
from typing import Any

from capoverso.modelli import Cliente, Prenotazione, StatoPrenotazione


def carica_vendite(percorso: Path) -> list[dict[str, Any]]:
    """Legge le vendite salvate; se il file non c'è ancora, restituisce una lista vuota."""
    if not percorso.exists():
        return []
    with open(percorso, encoding="utf-8") as file:
        try:
            vendite: list[dict[str, Any]] = json.load(file)
        except json.JSONDecodeError:
            raise ValueError(f"il file {percorso.name} è danneggiato")
    return vendite


def salva_vendite(vendite: list[dict[str, Any]], percorso: Path) -> None:
    """Scrive tutte le vendite nel file JSON."""
    with open(percorso, "w", encoding="utf-8") as file:
        json.dump(vendite, file, ensure_ascii=False, indent=2)


def prenotazione_come_dizionario(prenotazione: Prenotazione) -> dict[str, Any]:
    """Una prenotazione come dizionario di valori semplici, per il file JSON."""
    return {
        "numero": prenotazione.numero,
        "isbn": prenotazione.isbn,
        "titolo": prenotazione.titolo,
        "cliente": {
            "nome": prenotazione.cliente.nome,
            "telefono": prenotazione.cliente.telefono,
            "tessera": prenotazione.cliente.tessera,
        },
        "stato": prenotazione.stato.value,           # l'Enum si salva con il suo valore
    }


def prenotazione_da_dizionario(dati: dict[str, Any]) -> Prenotazione:
    """Ricostruisce una prenotazione dal dizionario letto dal file JSON."""
    cliente = Cliente(
        nome=dati["cliente"]["nome"],
        telefono=dati["cliente"]["telefono"],
        tessera=dati["cliente"]["tessera"],
    )
    return Prenotazione(
        numero=dati["numero"],
        isbn=dati["isbn"],
        titolo=dati["titolo"],
        cliente=cliente,
        stato=StatoPrenotazione(dati["stato"]),      # dal valore di nuovo all'Enum
    )


def carica_prenotazioni(percorso: Path) -> list[Prenotazione]:
    """Legge le prenotazioni salvate; se il file non c'è ancora, restituisce una lista vuota."""
    if not percorso.exists():
        return []
    with open(percorso, encoding="utf-8") as file:
        try:
            elenco = json.load(file)
        except json.JSONDecodeError:
            raise ValueError(f"il file {percorso.name} è danneggiato")
    prenotazioni: list[Prenotazione] = []
    for dati in elenco:
        prenotazioni.append(prenotazione_da_dizionario(dati))
    return prenotazioni


def salva_prenotazioni(prenotazioni: list[Prenotazione], percorso: Path) -> None:
    """Scrive tutte le prenotazioni nel file JSON."""
    elenco: list[dict[str, Any]] = []
    for prenotazione in prenotazioni:
        elenco.append(prenotazione_come_dizionario(prenotazione))
    with open(percorso, "w", encoding="utf-8") as file:
        json.dump(elenco, file, ensure_ascii=False, indent=2)
