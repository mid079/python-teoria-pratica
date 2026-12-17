# Soluzione 14.1: gli autori in ordine alfabetico, con i loro titoli
from sqlmodel import select

from capoverso.modelli import Autore
from prova import apri_sessione

sessione = apri_sessione()
for autore in sessione.exec(select(Autore).order_by(Autore.nome)):
    titoli = ", ".join(libro.titolo for libro in autore.libri)
    print(f"{autore.nome}: {titoli}")
