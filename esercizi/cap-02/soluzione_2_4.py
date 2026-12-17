# Soluzione 2.4: il conto alla rovescia delle copie
copie = 5
while copie > 0:
    print(f"Copie rimaste: {copie}")      # 1. la riga va indentata nel blocco
    copie -= 1                            # 2. copie - 1 calcola, ma non cambia copie
print("Esaurito")
