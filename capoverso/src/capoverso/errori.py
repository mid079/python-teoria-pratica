"""Le eccezioni di Capoverso: una
famiglia, con un antenato comune."""


class CapoversoErrore(Exception):
    """Un problema previsto dal programma di Capoverso."""


class IsbnNonValido(CapoversoErrore):
    """Un ISBN battuto male: le cifre o
    la cifra di controllo non tornano."""


class LibroNonTrovato(CapoversoErrore):
    """Un ISBN valido, ma di un libro che non è nel catalogo."""


class GiacenzaInsufficiente(CapoversoErrore):
    """Si è cercato di vendere un libro esaurito."""


class TransizioneNonAmmessa(CapoversoErrore):
    """Un cambio di stato che una prenotazione non può fare."""
