# Soluzione 21.3: una pagina di stato,
# per chi controlla che il sito sia vivo
from typing import Any

from sqlmodel import func, select

from capoverso.modelli import Libro
from capoverso.sito import SessioneDb, app, configurazione


@app.get("/stato")
def stato(sessione: SessioneDb) -> dict[str, Any]:
    """Risponde se il sito e il database funzionano,
    con l'ambiente e il numero di libri."""
    # una domanda vera al database
    libri = sessione.exec(
        select(func.count()).select_from(Libro)
    ).one()
    return {
        "stato": "ok",
        "ambiente": configurazione["sito"]["ambiente"],
        "libri": libri,
    }
