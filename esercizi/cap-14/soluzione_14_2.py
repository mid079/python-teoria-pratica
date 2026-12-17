# Soluzione 14.2: i libri di un editore, dal più recente
from sqlmodel import select

from capoverso.modelli import Editore
from prova import apri_sessione

sessione = apri_sessione()
nome = input("Editore: ").strip()
editore = sessione.exec(
    select(Editore).where(Editore.nome == nome)
).first()
if editore is None:
    print("Editore sconosciuto")
else:
    for libro in sorted(
        editore.libri, key=lambda libro: libro.anno, reverse=True
    ):
        print(f"{libro.anno}  {libro.titolo}  {libro.copie} copie")
