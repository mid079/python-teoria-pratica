"""L'importazione: porta catalogo, storico e
prenotazioni dai file al database, una volta sola."""
from sqlmodel import Session

from capoverso.banco import (
    FILE_CATALOGO,
    FILE_DATABASE,
    FILE_PRENOTAZIONI,
)
from capoverso.catalogo import carica_catalogo
from capoverso.database import (
    crea_motore,
    importa_catalogo,
    importa_prenotazioni,
    importa_storico,
)
from capoverso.statistiche import FILE_STORICO


def main() -> None:
    """Crea il database e lo riempie; se il
    database c'è già, non tocca niente."""
    if FILE_DATABASE.exists():
        print(f"Il database esiste già: {FILE_DATABASE}")
        print(
            "Per crearlo di nuovo, cancella "
            "il file e ripeti il comando."
        )
        return
    motore = crea_motore(f"sqlite:///{FILE_DATABASE}")
    with Session(motore) as sessione:
        libri = carica_catalogo(FILE_CATALOGO)
        importa_catalogo(sessione, libri)
        vendite = importa_storico(sessione, FILE_STORICO)
        prenotazioni = importa_prenotazioni(
            sessione, FILE_PRENOTAZIONI
        )
    print(f"Database creato: {FILE_DATABASE}")
    print(
        f"Libri: {len(libri)}, vendite dello storico: "
        f"{vendite}, prenotazioni: {prenotazioni}"
    )


if __name__ == "__main__":
    main()
