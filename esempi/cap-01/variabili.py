# Una scheda libro costruita con le variabili
titolo = "I promessi sposi"      # str: testo
autore = "Alessandro Manzoni"    # str
anno = 1827                      # int: numero intero
copie = 3                        # int
disponibile = True               # bool: vero o falso

print(titolo, "di", autore)
print("Prima edizione:", anno)
print("Copie in negozio:", copie)
print("Disponibile:", disponibile)

# type() dice di che tipo è un valore
print(type(titolo), type(anno), type(disponibile))

# Una f-string inserisce i valori delle variabili dentro il testo
print(f"{titolo} ({anno}) di {autore}: {copie} copie")
