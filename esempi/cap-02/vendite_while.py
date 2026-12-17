# while: il blocco si ripete finché la condizione resta vera
copie = 3

while copie > 0:
    print(f"Copie in negozio: {copie}. Ne vendo una.")
    copie = copie - 1      # senza questa riga il ciclo non finirebbe mai

print("Libro esaurito")
