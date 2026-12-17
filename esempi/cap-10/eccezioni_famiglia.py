# Ereditarietà: le eccezioni di Capoverso
# discendono tutte da CapoversoErrore
class CapoversoErrore(Exception):
    """Un problema previsto dal programma di Capoverso."""


class IsbnNonValido(CapoversoErrore):
    """Un ISBN battuto male."""


class GiacenzaInsufficiente(CapoversoErrore):
    """Un libro esaurito."""


def controlla(caso):
    if caso == 1:
        raise IsbnNonValido("ISBN non valido: 978880000005")
    if caso == 2:
        raise GiacenzaInsufficiente("I Malavoglia: esaurito")
    print("Tutto a posto")


for caso in [1, 2, 3]:
    try:
        controlla(caso)
    except CapoversoErrore as errore:   # raccoglie anche le figlie
        print(f"{type(errore).__name__}: {errore}")

print(issubclass(IsbnNonValido, CapoversoErrore))
print(issubclass(IsbnNonValido, Exception))
