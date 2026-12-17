"""I test dei modelli: lo sconto, la vendita, il libro e la prenotazione."""
from decimal import Decimal

import pytest

from capoverso.catalogo import Catalogo
from capoverso.errori import GiacenzaInsufficiente, TransizioneNonAmmessa
from capoverso.modelli import Cliente, Prenotazione, StatoPrenotazione, Vendita, calcola_sconto


@pytest.mark.parametrize(("totale", "atteso"), [
    (Decimal("39.70"), Decimal("1.99")),     # 1,985 si arrotonda per eccesso
    (Decimal("22.50"), Decimal("1.13")),     # 1,125 si arrotonda per eccesso
    (Decimal("20.00"), Decimal("1.00")),
    (Decimal("0.00"), Decimal("0.00")),
])
def test_sconto_della_tessera(totale: Decimal, atteso: Decimal) -> None:
    assert calcola_sconto(totale) == atteso


def test_sconto_con_altra_percentuale() -> None:
    assert calcola_sconto(Decimal("39.70"), Decimal("10")) == Decimal("3.97")


def test_totale_e_pagato_di_una_vendita(catalogo: Catalogo) -> None:
    vendita = Vendita()
    vendita.aggiungi(catalogo.libro("9788800000017"))
    vendita.aggiungi(catalogo.libro("9788800000062"))
    vendita.sconto = calcola_sconto(vendita.totale)
    assert vendita.totale == Decimal("22.00")
    assert vendita.sconto == Decimal("1.10")
    assert vendita.pagato == Decimal("20.90")


def test_vendere_toglie_una_copia(catalogo: Catalogo) -> None:
    libro = catalogo.libro("9788800000062")
    libro.vendi()
    assert libro.copie == 3


def test_non_si_vende_un_libro_esaurito(catalogo: Catalogo) -> None:
    libro = catalogo.libro("9788800000031")
    with pytest.raises(GiacenzaInsufficiente):
        libro.vendi()
    assert libro.copie == 0


def test_percorso_completo_di_una_prenotazione() -> None:
    prenotazione = Prenotazione(1, "9788800000055", "La coscienza di Zeno", Cliente("Anna Rossi"))
    for stato in [StatoPrenotazione.ORDINATA, StatoPrenotazione.ARRIVATA, StatoPrenotazione.RITIRATA]:
        prenotazione.passa_a(stato)
    assert prenotazione.stato == StatoPrenotazione.RITIRATA
    assert not prenotazione.aperta


def test_non_si_ritira_un_libro_non_arrivato() -> None:
    prenotazione = Prenotazione(1, "9788800000055", "La coscienza di Zeno", Cliente("Anna Rossi"))
    with pytest.raises(TransizioneNonAmmessa, match="richiesta non può diventare ritirata"):
        prenotazione.passa_a(StatoPrenotazione.RITIRATA)
    assert prenotazione.stato == StatoPrenotazione.RICHIESTA
