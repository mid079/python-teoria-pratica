"""Il banco di Capoverso: la cassa, lo
scontrino, le prenotazioni e il menu."""
import logging
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import httpx
from sqlalchemy import Engine
from sqlmodel import Session, col, select

from capoverso.calendario import data_italiana, oggi
from capoverso.catalogo import Catalogo, pulisci_isbn, valida_isbn
from capoverso.configurazione import (
    carica_configurazione,
    configura_log,
)
from capoverso.database import (
    crea_motore,
    libera_scadute,
    libro_da_scheda,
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
    in_centesimi,
)
from capoverso.openlibrary import (
    OpenLibraryNonRisponde,
    crea_client,
    scheda_da_isbn,
)

# I file dei dati stanno nella cartella
# dati, accanto ai moduli del pacchetto
CARTELLA_DATI = Path(__file__).parent / "dati"
FILE_CATALOGO = CARTELLA_DATI / "catalogo.csv"
FILE_PRENOTAZIONI = CARTELLA_DATI / "prenotazioni.json"
FILE_DATABASE = CARTELLA_DATI / "capoverso.db"
# le schede già scaricate da Open Library
CARTELLA_CACHE = CARTELLA_DATI / "cache"

log = logging.getLogger(__name__)


def euro(importo: Decimal) -> str:
    """Scrive un importo all'italiana,
    con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def riga(voce: str, importo: Decimal) -> str:
    """Una riga di scontrino: la voce
    a sinistra, l'importo a destra."""
    return f"{voce:<26}{euro(importo):>8}"


def stampa_scontrino(vendita: Vendita) -> None:
    """Stampa le righe dei libri, poi il
    totale, lo sconto e l'importo da pagare."""
    print("-" * 34)
    for voce in vendita.righe:
        print(riga(voce.libro.titolo, voce.prezzo))
    print("-" * 34)
    print(riga("Totale", vendita.totale))
    if vendita.sconto > 0:
        print(riga("Sconto tessera", -vendita.sconto))
    print(riga("Da pagare", vendita.pagato))
    print("-" * 34)


def nuova_vendita(catalogo: Catalogo) -> Vendita:
    """Compone lo scontrino alla cassa e restituisce
    la vendita, non ancora registrata."""
    vendita = Vendita()
    print(
        "Scrivi gli ISBN uno alla volta, "
        "poi fine per chiudere lo scontrino."
    )
    while True:
        testo = input("ISBN: ").strip()
        if testo == "fine":
            break
        if testo == "":
            continue
        try:
            libro = catalogo.libro(testo)
            vendita.aggiungi(libro)
        except CapoversoErrore as errore:
            print(errore)
            continue
        print(
            f"Aggiunto: {libro.titolo}, {euro(libro.prezzo)} euro"
        )

    if len(vendita.righe) == 0:
        print("Carrello vuoto: nessuno scontrino")
        return vendita
    risposta = (
        input("Il cliente ha la tessera? (s/n) ").strip().lower()
    )
    if risposta in ("s", "si", "sì"):
        vendita.sconto_centesimi = in_centesimi(
            calcola_sconto(vendita.totale)
        )
    stampa_scontrino(vendita)
    return vendita


def nuova_prenotazione(sessione: Session) -> None:
    """Registra la prenotazione di un libro per un cliente."""
    testo = input("ISBN del libro: ").strip()
    try:
        libro = Catalogo(sessione).libro(testo)
    except CapoversoErrore as errore:
        print(errore)
        return
    nome = input("Nome del cliente: ").strip()
    telefono = input("Telefono: ").strip()
    prenotazione = Prenotazione(
        libro=libro, cliente=Cliente(nome=nome, telefono=telefono)
    )
    sessione.add(prenotazione)
    sessione.commit()  # qui il database dà il numero
    print(f"Prenotazione registrata: {prenotazione}")


def aggiorna_prenotazione(sessione: Session) -> None:
    """Fa passare una prenotazione a un
    nuovo stato, scelto per nome."""
    testo = input("Numero della prenotazione: ").strip()
    prenotazione = None
    if testo.isdigit():
        prenotazione = sessione.get(Prenotazione, int(testo))
    if prenotazione is None:
        print("Non c'è una prenotazione con questo numero")
        return
    print(prenotazione)
    nome_stato = (
        input(
            "Nuovo stato (ordinata, "
            "arrivata, ritirata, annullata): "
        )
        .strip()
        .lower()
    )
    try:
        prenotazione.passa_a(StatoPrenotazione(nome_stato))
    except ValueError:
        print(f"Stato sconosciuto: {nome_stato}")
        return
    except CapoversoErrore as errore:
        print(f"Impossibile: {errore}")
        return
    sessione.commit()
    print(f"Aggiornata: {prenotazione}")


def prepara_ordine(sessione: Session) -> None:
    """Elenca i libri da ordinare: gli esauriti
    e quelli prenotati, ancora da ordinare."""
    da_ordinare: list[str] = []
    for libro in Catalogo(sessione).esauriti():
        da_ordinare.append(
            f"{libro.isbn}  {libro.titolo} (esaurito)"
        )
    domanda = select(Prenotazione).where(
        Prenotazione.stato == StatoPrenotazione.RICHIESTA
    )
    richieste = sessione.exec(domanda).all()
    for prenotazione in richieste:
        da_ordinare.append(
            f"{prenotazione.libro.isbn}  "
            f"{prenotazione.libro.titolo} "
            f"(prenotato da {prenotazione.cliente.nome})"
        )
    if len(da_ordinare) == 0:
        print("Niente da ordinare")
        return
    print("Ordine al distributore:")
    for voce in da_ordinare:
        print(f"- {voce}")
    if len(richieste) > 0:
        risposta = (
            input("Segno le prenotazioni come ordinate? (s/n) ")
            .strip()
            .lower()
        )
        if risposta in ("s", "si", "sì"):
            for prenotazione in richieste:
                prenotazione.passa_a(StatoPrenotazione.ORDINATA)
            sessione.commit()
            print(f"Prenotazioni ordinate: {len(richieste)}")


def prenotazioni_aperte(
    sessione: Session, giorni_per_ritirare: int
) -> None:
    """Stampa le prenotazioni non ancora ritirate o
    annullate, con la scadenza dei libri arrivati."""
    aperte = 0
    domanda = select(Prenotazione).order_by(
        col(Prenotazione.numero)
    )
    for prenotazione in sessione.exec(domanda):
        if prenotazione.aperta:
            print(prenotazione)
            scadenza = prenotazione.scadenza(giorni_per_ritirare)
            if scadenza is not None:
                print(
                    "    da ritirare entro il "
                    f"{data_italiana(scadenza)}"
                )
            aperte += 1
    if aperte == 0:
        print("Nessuna prenotazione aperta")


def nuovo_libro(sessione: Session, client: httpx.Client) -> None:
    """Aggiunge al catalogo un libro nuovo,
    con la scheda presa da Open Library."""
    isbn = pulisci_isbn(input("ISBN del libro nuovo: ").strip())
    if not valida_isbn(isbn):
        print(f"ISBN non valido: {isbn}")
        return
    if isbn in Catalogo(sessione):
        print("Questo libro è già nel catalogo")
        return
    try:
        scheda = scheda_da_isbn(client, isbn, CARTELLA_CACHE)
    except OpenLibraryNonRisponde:
        print("Open Library non risponde: riprova più tardi")
        return
    if scheda is None:
        print("Open Library non conosce questo ISBN")
        return
    autori = ", ".join(scheda.autori)
    print(
        f"Trovato: {scheda.titolo}, {autori} "
        f"({scheda.editore}, {scheda.anno})"
    )
    genere = input("Genere: ").strip()
    try:
        prezzo = Decimal(
            input("Prezzo: ").strip().replace(",", ".")
        )
        copie = int(input("Copie: ").strip())
    except (InvalidOperation, ValueError):
        print(
            "Prezzo o copie non validi: "
            "il libro non è stato aggiunto"
        )
        return
    libro = libro_da_scheda(sessione, scheda, genere, prezzo, copie)
    sessione.add(libro)
    sessione.commit()
    log.info("Libro aggiunto al catalogo: %s", libro.isbn)
    print(f"Aggiunto al catalogo: {libro}")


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
    print("8  Nuovo libro dall'ISBN")
    print("0  Esci")


def esegui(
    scelta: str,
    sessione: Session,
    configurazione: dict[str, Any],
    client: httpx.Client,
) -> None:
    """Esegue l'operazione scelta nel menu, con la
    sessione, la configurazione e il client dati."""
    if scelta == "1":
        vendita = nuova_vendita(Catalogo(sessione))
        if len(vendita.righe) > 0:
            try:
                numero = registra_vendita(sessione, vendita)
                print(f"Vendita n. {numero} registrata")
            except CapoversoErrore as errore:
                print(f"Vendita annullata: {errore}")
    elif scelta == "2":
        parola = input("Parola del titolo: ").strip()
        trovati = Catalogo(sessione).cerca(parola)
        if len(trovati) == 0:
            print("Nessun titolo trovato")
        for libro in trovati:
            print(f"{libro.isbn}  {libro}: {libro.copie} copie")
    elif scelta == "3":
        prepara_ordine(sessione)
    elif scelta == "4":
        numero_vendite, incasso = riepilogo(sessione)
        print(
            f"Vendite: {numero_vendite}, "
            f"incasso: {euro(incasso)} euro"
        )
        print("I più venduti:")
        for titolo, copie in piu_venduti(sessione):
            print(f"  {titolo:<26}{copie:>5} copie")
    elif scelta == "5":
        nuova_prenotazione(sessione)
    elif scelta == "6":
        prenotazioni_aperte(
            sessione,
            configurazione["negozio"]["giorni_per_ritirare"],
        )
    elif scelta == "7":
        aggiorna_prenotazione(sessione)
    elif scelta == "8":
        nuovo_libro(sessione, client)
    else:
        print("Scelta non valida")


def main() -> None:
    """Il programma del banco: apre il database,
    poi mostra il menu finché non si esce."""
    if not FILE_DATABASE.exists():
        print(
            "Il database non c'è ancora: "
            "crealo con uv run importa-dati"
        )
        return
    configurazione = carica_configurazione()
    configura_log(configurazione)
    log.info("Banco aperto")
    motore: Engine = crea_motore(f"sqlite:///{FILE_DATABASE}")
    client = crea_client(
        configurazione["openlibrary"]["user_agent"]
    )
    with Session(motore) as sessione:
        print(
            f"{configurazione['negozio']['nome']} "
            f"- cassa - {data_italiana(oggi())}"
        )
        print(f"Catalogo: {len(Catalogo(sessione))} libri, "
              f"{riepilogo(sessione)[0]} vendite registrate")
        giorni = configurazione["negozio"]["giorni_per_ritirare"]
        for prenotazione in libera_scadute(
            sessione, giorni, oggi()
        ):
            print(
                "Prenotazione liberata, il libro "
                f"torna sullo scaffale: {prenotazione}"
            )

    while True:
        stampa_menu()
        scelta = input("Scelta: ").strip()
        if scelta == "0":
            client.close()
            log.info("Banco chiuso")
            print("Arrivederci")
            break
        try:
            # una sessione nuova per ogni operazione
            with Session(motore) as sessione:
                esegui(scelta, sessione, configurazione, client)
        except Exception:
            log.exception(
                "Errore inatteso nell'operazione %s", scelta
            )
            print(
                "Qualcosa è andato storto: "
                "i dettagli sono nel registro"
            )


if __name__ == "__main__":
    main()
