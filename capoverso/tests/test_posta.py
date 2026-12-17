"""I test della posta: un server SMTP vero, ma
di prova, che tiene i messaggi in memoria."""
import socket
from collections.abc import Iterator
from email import message_from_bytes, policy
from email.message import EmailMessage
from typing import Any

import pytest
from aiosmtpd.controller import Controller
from aiosmtpd.smtp import SMTP, Envelope, Session

from capoverso.posta import componi_email, invia_email


class Casella:
    """Il gestore del server di prova: invece
    di consegnare i messaggi, li conserva."""

    def __init__(self) -> None:
        self.messaggi: list[EmailMessage] = []

    async def handle_DATA(
        self, server: SMTP, sessione: Session, busta: Envelope
    ) -> str:
        assert isinstance(busta.content, bytes)
        messaggio = message_from_bytes(
            busta.content, policy=policy.default
        )
        assert isinstance(messaggio, EmailMessage)
        self.messaggi.append(messaggio)
        return "250 OK"  # la risposta di un server soddisfatto


def porta_libera() -> int:
    """Una porta che nessuno sta usando,
    scelta dal sistema operativo."""
    with socket.socket() as prova:
        prova.bind(("127.0.0.1", 0))
        porta: int = prova.getsockname()[1]
        return porta


@pytest.fixture
def server() -> Iterator[tuple[Casella, dict[str, Any]]]:
    """Avvia il server di prova e restituisce la
    casella e le impostazioni per raggiungerlo."""
    casella = Casella()
    porta = porta_libera()
    controllore = Controller(
        casella, hostname="127.0.0.1", port=porta
    )
    controllore.start()  # il server gira in un altro filo
    yield (
        casella,
        {
            "server": "127.0.0.1",
            "porta": porta,
            "starttls": False,
        },
    )
    controllore.stop()


def test_messaggio_con_allegato() -> None:
    messaggio = componi_email(
        "da@prova.example",
        "a@prova.example",
        "Oggetto",
        "Testo",
        b"dati",
        "vendite.xlsx",
    )
    parti = list(messaggio.iter_parts())
    assert [parte.get_content_type() for parte in parti] == [
        "text/plain",
        "application/octet-stream",
    ]
    assert parti[1].get_filename() == "vendite.xlsx"


def test_invio(server: tuple[Casella, dict[str, Any]]) -> None:
    casella, impostazioni = server
    messaggio = componi_email(
        "da@prova.example",
        "a@prova.example",
        "Report della settimana",
        "Il testo del report.",
        b"dati",
        "vendite.xlsx",
    )
    invia_email(messaggio, impostazioni)
    ricevuto = casella.messaggi[0]
    assert ricevuto["Subject"] == "Report della settimana"
    corpo = ricevuto.get_body(preferencelist=("plain",))
    assert corpo is not None
    assert corpo.get_content().strip() == "Il testo del report."
    allegato = next(ricevuto.iter_attachments())
    assert allegato.get_content() == b"dati"
