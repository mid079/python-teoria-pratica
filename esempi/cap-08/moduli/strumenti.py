# strumenti.py: un modulo con due
# funzioni da usare in altri programmi


def euro(importo):
    """Scrive un importo all'italiana,
    con due decimali e la virgola."""
    return f"{importo:.2f}".replace(".", ",")


def separatore(lunghezza=34):
    print("-" * lunghezza)
