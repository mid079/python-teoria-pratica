# Soluzione 5.1: il cognome dell'autore, per ordinare gli scaffali
def cognome(autore):
    """Restituisce l'ultima parola del
    nome dell'autore, in maiuscolo."""
    # split() divide il testo nelle sue parole
    parole = autore.strip().split()
    return parole[-1].upper()


print(cognome("Alessandro Manzoni"))
print(cognome("  Italo Svevo "))
print(cognome("Giovanni Verga"))
