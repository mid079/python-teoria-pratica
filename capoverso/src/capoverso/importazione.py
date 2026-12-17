"""L'importazione: porta il catalogo e lo storico dai file al database, una volta sola."""
from capoverso.banco import FILE_CATALOGO, FILE_DATABASE
from capoverso.catalogo import carica_catalogo
from capoverso.database import connetti, importa_catalogo, importa_storico
from capoverso.statistiche import FILE_STORICO


def main() -> None:
    """Crea il database e lo riempie; se il database c'è già, non tocca niente."""
    if FILE_DATABASE.exists():
        print(f"Il database esiste già: {FILE_DATABASE}")
        return
    connessione = connetti(FILE_DATABASE)
    catalogo = carica_catalogo(FILE_CATALOGO)
    importa_catalogo(connessione, catalogo)
    vendite = importa_storico(connessione, FILE_STORICO)
    connessione.close()
    print(f"Database creato: {FILE_DATABASE}")
    print(f"Libri importati: {len(catalogo)}, vendite dello storico: {vendite}")


if __name__ == "__main__":
    main()
