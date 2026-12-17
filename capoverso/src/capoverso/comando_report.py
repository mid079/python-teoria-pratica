"""Il comando report: il riepilogo di un mese
o di una settimana, a video o per posta."""
import argparse
import logging
from datetime import date

import pandas as pd

from capoverso.banco import FILE_DATABASE
from capoverso.calendario import MESI, data_italiana, oggi
from capoverso.configurazione import (
    carica_configurazione,
    configura_log,
)
from capoverso.database import crea_motore
from capoverso.foglio import allegato_excel
from capoverso.posta import componi_email, invia_email
from capoverso.report import (
    fra,
    leggi_libri,
    leggi_vendite,
    libri_fermi,
    settimana_prima,
    testo_report,
)

log = logging.getLogger(__name__)


def mese_da_testo(testo: str) -> pd.Period:
    """Un mese scritto come AAAA-MM, per l'opzione
    --mese; un errore chiaro se non lo è."""
    try:
        return pd.Period(
            date.fromisoformat(f"{testo}-01"), freq="M"
        )
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"mese non valido: {testo!r}, scrivilo come 2025-12"
        ) from None


def leggi_argomenti(
    argomenti: list[str] | None = None,
) -> argparse.Namespace:
    """Le opzioni del comando report, lette dalla
    riga di comando o dalla lista indicata."""
    parser = argparse.ArgumentParser(
        prog="report",
        description="Il report delle vendite di Capoverso.",
    )
    periodo = parser.add_mutually_exclusive_group()
    periodo.add_argument(
        "--mese",
        type=mese_da_testo,
        help="il mese del report, come 2025-12 "
             "(di solito: l'ultimo con vendite)",
    )
    periodo.add_argument(
        "--settimana",
        action="store_true",
        help="la settimana appena conclusa, da lunedì a domenica",
    )
    parser.add_argument(
        "--giorno",
        type=date.fromisoformat,
        help="il giorno da cui contare la settimana, "
             "come 2025-12-29 (di solito: oggi)",
    )
    parser.add_argument(
        "--invia",
        action="store_true",
        help="manda il report per posta, con le "
             "vendite in un file Excel allegato",
    )
    return parser.parse_args(argomenti)


def prepara(opzioni: argparse.Namespace, vendite: pd.DataFrame,
            libri: pd.DataFrame) -> tuple[str, str, pd.DataFrame]:
    """Il titolo, il testo del report e le righe
    vendute nel periodo chiesto dalle opzioni."""
    if opzioni.settimana:
        dal, al = settimana_prima(opzioni.giorno or oggi())
        titolo = (
            "Report della settimana dal "
            f"{data_italiana(dal)} al {data_italiana(al)}"
        )
    else:
        mese = opzioni.mese or vendite["data"].max().to_period("M")
        dal, al = mese.start_time.date(), mese.end_time.date()
        titolo = f"Report di {MESI[mese.month - 1]} {mese.year}"
    # gli ultimi tre mesi
    dal_fermi = (pd.Period(al, freq="M") - 2).start_time.date()
    periodo = fra(vendite, dal, al)
    testo = testo_report(
        titolo,
        periodo,
        libri_fermi(libri, vendite, dal_fermi),
        dal_fermi,
    )
    return titolo, testo, periodo


def main(argomenti: list[str] | None = None) -> int:
    """Il comando report: stampa il report e, con
    --invia, lo manda per posta. 0 se va tutto bene."""
    opzioni = leggi_argomenti(argomenti)
    configurazione = carica_configurazione()
    configura_log(configurazione)
    try:
        motore = crea_motore(f"sqlite:///{FILE_DATABASE}")
        vendite = leggi_vendite(motore)
        if vendite.empty:
            print("Nel database non ci sono ancora vendite.")
            return 0
        titolo, testo, periodo = prepara(
            opzioni, vendite, leggi_libri(motore)
        )
        print(testo)
        if opzioni.invia:
            email = configurazione["email"]
            messaggio = componi_email(
                email["mittente"],
                email["destinatario"],
                f"{configurazione['negozio']['nome']}: {titolo}",
                testo,
                allegato_excel(periodo),
                "vendite.xlsx",
            )
            invia_email(messaggio, email)
            log.info(
                "%s inviato a %s", titolo, email["destinatario"]
            )
            print(f"\nReport inviato a {email['destinatario']}")
    except Exception:
        # chi non è davanti allo schermo legge qui
        log.exception("Il report non è partito")
        print(
            "Il report non è partito: i dettagli sono nel registro"
        )
        return 1
    return 0
