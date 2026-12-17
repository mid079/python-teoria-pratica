# Soluzione 14.3: cambiare il prezzo di un libro
from decimal import Decimal

from capoverso.banco import euro
from capoverso.catalogo import Catalogo
from capoverso.modelli import in_centesimi
from prova import apri_sessione


def cambia_prezzo(sessione, isbn, nuovo_prezzo):
    """Cambia il prezzo del libro e lo salva;
    restituisce il prezzo di prima."""
    libro = Catalogo(sessione).libro(isbn)
    vecchio = libro.prezzo
    libro.prezzo_centesimi = in_centesimi(nuovo_prezzo)
    sessione.commit()
    return vecchio


sessione = apri_sessione()
vecchio = cambia_prezzo(sessione, "9788800000062", Decimal("10.50"))
nuovo = Catalogo(sessione).libro("9788800000062").prezzo
print(f"Cuore: da {euro(vecchio)} a {euro(nuovo)} euro")
