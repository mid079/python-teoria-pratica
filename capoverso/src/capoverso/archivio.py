"""L'archivio delle vendite di Capoverso, conservato in un file JSON."""
import json


def carica_vendite(percorso):
    """Legge le vendite salvate; se il file non c'è ancora, restituisce una lista vuota."""
    if not percorso.exists():
        return []
    with open(percorso, encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            raise ValueError(f"il file {percorso.name} è danneggiato")


def salva_vendite(vendite, percorso):
    """Scrive tutte le vendite nel file JSON."""
    with open(percorso, "w", encoding="utf-8") as file:
        json.dump(vendite, file, ensure_ascii=False, indent=2)
