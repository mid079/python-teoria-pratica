# Soluzione 5.4: un titolo accorciato
# per le etichette degli scaffali
def titolo_breve(titolo, lunghezza=15):
    """Restituisce il titolo intero se ci sta,
    altrimenti l'inizio seguito da tre puntini."""
    if len(titolo) <= lunghezza:
        return titolo
    # tre caratteri lasciati ai puntini
    return titolo[:lunghezza - 3] + "..."


print(titolo_breve("Cuore"))
print(titolo_breve("Le avventure di Pinocchio"))
print(titolo_breve("Le avventure di Pinocchio", 20))
