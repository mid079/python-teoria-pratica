# Soluzione 8.2: importando isbn.py, la sua prova non parte
from isbn import pulisci_isbn, valida_isbn

codice = pulisci_isbn("978 88 00000 06 2")
print(f"{codice} valido: {valida_isbn(codice)}")
