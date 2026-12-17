# modificare.py: cambiare e cancellare oggetti salvati
from sqlmodel import select

from libreria_prova import Libro, apri_libreria

sessione = apri_libreria()

cuore = sessione.get(Libro, "9788800000062")
cuore.copie -= 1                                  # si cambia l'oggetto, come sempre
sessione.commit()                                 # e il commit scrive l'UPDATE
print(sessione.get(Libro, "9788800000062").copie)

malavoglia = sessione.get(Libro, "9788800000031")
sessione.delete(malavoglia)                       # segna l'oggetto da cancellare
sessione.commit()                                 # il commit scrive il DELETE
print(len(sessione.exec(select(Libro)).all()), "libri nel catalogo")
