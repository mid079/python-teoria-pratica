"""Il banco di Capoverso: la cassa, lo scontrino, le prenotazioni e il menu."""
from decimal import Decimal
from pathlib import Path

from capoverso.archivio import carica_prenotazioni, salva_prenotazioni
from capoverso.catalogo import Catalogo
from capoverso.database import (
    carica_catalogo_db,
    connetti,
    piu_venduti,
    registra_vendita,
    riepilogo,
)
from capoverso.errori import CapoversoErrore
from capoverso.modelli import (
    Cliente,
    Prenotazione,
    StatoPrenotazione,
    Vendita,
    calcola_sconto,
)

# I file dei dati stanno nella cartella dati, accanto ai moduli del pacchetto
CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"
FILE_DATABASE = CARTELLA_DATI / "capoverso.db"
FILE_PRENOTAZIONI = CARTELLA_DATI / "prenotazioni.json"


def euro(importo: Decimal) -> str:
    """Scrive un importo all'italiana, con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def riga(voce: str, importo: Decimal) -> str:
    """Una riga di scontrino: la voce a sinistra, l'importo a destra."""
    return f"{voce:<26}{euro(importo):>8}"


def stampa_scontrino(vendita: Vendita) -> None:
    """Stampa le righe dei libri, poi il totale, lo sconto e l'importo da pagare."""
    print("-" * 34)
    for voce in vendita.righe:
        print(riga(voce.titolo, voce.prezzo))
    print("-" * 34)
    print(riga("Totale", vendita.totale))
    if vendita.sconto > 0:
        print(riga("Sconto tessera", -vendita.sconto))
    print(riga("Da pagare", vendita.pagato))
    print("-" * 34)


def nuova_vendita(catalogo: Catalogo) -> Vendita:
    """Gestisce una vendita alla cassa e la restituisce."""
    vendita = Vendita()
    print("Scrivi gli ISBN uno alla volta, poi fine per chiudere lo scontrino.")
    while True:
        testo = input("ISBN: ").strip()
        if testo == "fine":
            break
        if testo == "":
            continue
        try:
            libro = catalogo.libro(testo)
            libro.vendi()
        except CapoversoErrore as errore:
            print(errore)
            continue
        vendita.aggiungi(libro)
        print(f"Aggiunto: {libro.titolo}, {euro(libro.prezzo)} euro")

    if len(vendita.righe) == 0:
        print("Carrello vuoto: nessuno scontrino")
        return vendita
    risposta = input("Il cliente ha la tessera? (s/n) ").strip().lower()
    if risposta in ("s", "si", "sì"):
        vendita.sconto = calcola_sconto(vendita.totale)
    stampa_scontrino(vendita)
    return vendita


def nuova_prenotazione(catalogo: Catalogo, prenotazioni: list[Prenotazione]) -> bool:
    """Registra la prenotazione di un libro; restituisce True se è andata a buon fine."""
    testo = input("ISBN del libro: ").strip()
    try:
        libro = catalogo.libro(testo)
    except CapoversoErrore as errore:
        print(errore)
        return False
    nome = input("Nome del cliente: ").strip()
    telefono = input("Telefono: ").strip()
    numero = len(prenotazioni) + 1
    prenotazione = Prenotazione(numero, libro.isbn, libro.titolo, Cliente(nome, telefono))
    prenotazioni.append(prenotazione)
    print(f"Prenotazione registrata: {prenotazione}")
    return True


def aggiorna_prenotazione(prenotazioni: list[Prenotazione]) -> None:
    """Fa passare una prenotazione a un nuovo stato, scelto per nome."""
    testo = input("Numero della prenotazione: ").strip()
    if not testo.isdigit() or not 1 <= int(testo) <= len(prenotazioni):
        print("Non c'è una prenotazione con questo numero")
        return
    prenotazione = prenotazioni[int(testo) - 1]
    print(prenotazione)
    nome_stato = input("Nuovo stato (ordinata, arrivata, ritirata, annullata): ").strip().lower()
    try:
        prenotazione.passa_a(StatoPrenotazione(nome_stato))
    except ValueError:
        print(f"Stato sconosciuto: {nome_stato}")
        return
    except CapoversoErrore as errore:
        print(f"Impossibile: {errore}")
        return
    print(f"Aggiornata: {prenotazione}")


def prepara_ordine(catalogo: Catalogo, prenotazioni: list[Prenotazione]) -> None:
    """Elenca i libri da ordinare: gli esauriti e quelli prenotati, ancora da ordinare."""
    da_ordinare: list[str] = []
    for libro in catalogo.esauriti():
        da_ordinare.append(f"{libro.isbn}  {libro.titolo} (esaurito)")
    richieste: list[Prenotazione] = []
    for prenotazione in prenotazioni:
        if prenotazione.stato == StatoPrenotazione.RICHIESTA:
            richieste.append(prenotazione)
            da_ordinare.append(f"{prenotazione.isbn}  {prenotazione.titolo} "
                               f"(prenotato da {prenotazione.cliente.nome})")
    if len(da_ordinare) == 0:
        print("Niente da ordinare")
        return
    print("Ordine al distributore:")
    for voce in da_ordinare:
        print(f"- {voce}")
    if len(richieste) > 0:
        risposta = input("Segno le prenotazioni come ordinate? (s/n) ").strip().lower()
        if risposta in ("s", "si", "sì"):
            for prenotazione in richieste:
                prenotazione.passa_a(StatoPrenotazione.ORDINATA)
            print(f"Prenotazioni ordinate: {len(richieste)}")


def stampa_menu() -> None:
    """Mostra le operazioni disponibili alla cassa."""
    print()
    print("1  Nuova vendita")
    print("2  Cerca un titolo")
    print("3  Prepara l'ordine")
    print("4  Riepilogo delle vendite")
    print("5  Nuova prenotazione")
    print("6  Prenotazioni aperte")
    print("7  Aggiorna una prenotazione")
    print("0  Esci")


def main() -> None:
    """Il programma del banco: apre il database, poi mostra il menu finché non si esce."""
    if not FILE_DATABASE.exists():
        print("Il database non c'è ancora: crealo con uv run importa-dati")
        return
    connessione = connetti(FILE_DATABASE)
    catalogo = carica_catalogo_db(connessione)
    try:
        prenotazioni = carica_prenotazioni(FILE_PRENOTAZIONI)
    except ValueError as errore:
        print(f"Problema nei dati: {errore}")
        return

    numero_vendite, _ = riepilogo(connessione)
    print("Capoverso - cassa")
    print(f"Catalogo caricato: {len(catalogo)} libri, {numero_vendite} vendite registrate")

    while True:
        stampa_menu()
        scelta = input("Scelta: ").strip()
        if scelta == "1":
            vendita = nuova_vendita(catalogo)
            if len(vendita.righe) > 0:
                try:
                    numero = registra_vendita(connessione, vendita)
                    print(f"Vendita n. {numero} registrata")
                except CapoversoErrore as errore:
                    print(f"Vendita annullata: {errore}")
                catalogo = carica_catalogo_db(connessione)     # le copie come sono nel database
        elif scelta == "2":
            parola = input("Parola del titolo: ").strip()
            trovati = catalogo.cerca(parola)
            if len(trovati) == 0:
                print("Nessun titolo trovato")
            for libro in trovati:
                print(f"{libro.isbn}  {libro}: {libro.copie} copie")
        elif scelta == "3":
            prepara_ordine(catalogo, prenotazioni)
            salva_prenotazioni(prenotazioni, FILE_PRENOTAZIONI)
        elif scelta == "4":
            numero_vendite, incasso = riepilogo(connessione)
            print(f"Vendite: {numero_vendite}, incasso: {euro(incasso)} euro")
            print("I più venduti:")
            for titolo, copie in piu_venduti(connessione):
                print(f"  {titolo:<26}{copie:>5} copie")
        elif scelta == "5":
            if nuova_prenotazione(catalogo, prenotazioni):
                salva_prenotazioni(prenotazioni, FILE_PRENOTAZIONI)
        elif scelta == "6":
            aperte = 0
            for prenotazione in prenotazioni:
                if prenotazione.aperta:
                    print(prenotazione)
                    aperte += 1
            if aperte == 0:
                print("Nessuna prenotazione aperta")
        elif scelta == "7":
            aggiorna_prenotazione(prenotazioni)
            salva_prenotazioni(prenotazioni, FILE_PRENOTAZIONI)
        elif scelta == "0":
            connessione.close()
            print("Arrivederci")
            break
        else:
            print("Scelta non valida")


if __name__ == "__main__":
    main()
