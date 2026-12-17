# Soluzione 7.1: chiedere un numero di
# copie finché la risposta non è valida
def chiedi_copie():
    """Chiede quante copie sono arrivate;
    accetta solo numeri interi non negativi."""
    while True:
        testo = input("Copie arrivate: ").strip()
        try:
            copie = int(testo)
        except ValueError:
            print("Scrivi un numero intero, per esempio 3")
            continue
        if copie < 0:
            print("Le copie non possono essere negative")
            continue
        return copie


copie = chiedi_copie()
print(f"Registrate {copie} copie")
