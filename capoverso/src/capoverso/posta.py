"""La posta di Capoverso: un messaggio con
un allegato, spedito a un server SMTP."""
import smtplib
from email.message import EmailMessage
from typing import Any


def componi_email(
    mittente: str,
    destinatario: str,
    oggetto: str,
    testo: str,
    allegato: bytes,
    nome_allegato: str,
) -> EmailMessage:
    """Un messaggio con il testo nel
    corpo e un file Excel allegato."""
    messaggio = EmailMessage()
    messaggio["From"] = mittente
    messaggio["To"] = destinatario
    messaggio["Subject"] = oggetto
    messaggio.set_content(testo)  # il corpo, in testo semplice
    # Un file binario qualunque: il programma di
    # posta lo riconosce dall'estensione del nome
    messaggio.add_attachment(
        allegato,
        maintype="application",
        subtype="octet-stream",
        filename=nome_allegato,
    )
    return messaggio


def invia_email(
    messaggio: EmailMessage, impostazioni: dict[str, Any]
) -> None:
    """Spedisce il messaggio con il server indicato
    nella sezione [email] della configurazione."""
    with smtplib.SMTP(
        impostazioni["server"], impostazioni["porta"], timeout=30
    ) as server:
        if impostazioni["starttls"]:
            # da qui in poi, la connessione è cifrata
            server.starttls()
        if "utente" in impostazioni:
            server.login(
                impostazioni["utente"], impostazioni["password"]
            )
        server.send_message(messaggio)
