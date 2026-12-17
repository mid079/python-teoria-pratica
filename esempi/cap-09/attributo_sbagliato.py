# Con una classe, lo stesso errore di
# battitura produce un messaggio più preciso
from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Libro:
    titolo: str
    prezzo: Decimal


libro = Libro("Cuore", Decimal("9.50"))
print(f"Titolo: {libro.titolo}")
print(f"Prezzo: {libro.prezo}")            # prezo invece di prezzo
