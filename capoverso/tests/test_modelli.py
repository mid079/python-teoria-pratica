"""I test dei modelli: lo sconto, la
vendita, il libro e la prenotazione."""
from datetime import date
from decimal import Decimal

import pytest
from sqlmodel import Session

from capoverso.catalogo import Catalogo
from capoverso.errori import (
    GiacenzaInsufficiente,
    TransizioneNonAmmessa,
)
from capoverso.modelli import (
    Cliente,
    Prenotazione,
    StatoPrenotazione,
    Vendita,
    calcola_sconto,
    da_centesimi,
    in_centesimi,
)


@pytest.mark.parametrize(("totale", "atteso"), [
    # 1,985 si arrotonda per eccesso
    (Decimal("39.70"), Decimal("1.99")),
    # 1,125 si arrotonda per eccesso
    (Decimal("22.50"), Decimal("1.13")),
    (Decimal("20.00"), Decimal("1.00")),
    (Decimal("0.00"), Decimal("0.00")),
])
def test_sconto_della_tessera(
    totale: Decimal, atteso: Decimal
) -> None:
    assert calcola_sconto(totale) == atteso


def test_sconto_con_altra_percentuale() -> None:
    assert calcola_sconto(
        Decimal("39.70"), Decimal("10")
    ) == Decimal("3.97")


@pytest.mark.parametrize(("euro", "centesimi"), [
    (Decimal("12.50"), 1250),
    (Decimal("0.99"), 99),
    (Decimal("7"), 700),
])
def test_centesimi_andata_e_ritorno(
    euro: Decimal, centesimi: int
) -> None:
    assert in_centesimi(euro) == centesimi
    assert da_centesimi(centesimi) == euro


def test_totale_e_pagato_di_una_vendita(catalogo: Catalogo) -> None:
    vendita = Vendita()
    vendita.aggiungi(catalogo.libro("9788800000017"))
    vendita.aggiungi(catalogo.libro("9788800000062"))
    vendita.sconto_centesimi = in_centesimi(
        calcola_sconto(vendita.totale)
    )
    assert vendita.totale == Decimal("22.00")
    assert vendita.sconto == Decimal("1.10")
    assert vendita.pagato == Decimal("20.90")


def test_non_piu_copie_di_quelle_in_negozio(
    catalogo: Catalogo,
) -> None:
    vendita = Vendita()
    libro = catalogo.libro("9788800000017")              # tre copie
    for _ in range(3):
        vendita.aggiungi(libro)
    with pytest.raises(
        GiacenzaInsufficiente, match="I promessi sposi: esaurito"
    ):
        vendita.aggiungi(libro)
    assert len(vendita.righe) == 3


def test_non_si_vende_un_libro_esaurito(catalogo: Catalogo) -> None:
    with pytest.raises(GiacenzaInsufficiente):
        Vendita().aggiungi(catalogo.libro("9788800000031"))


def test_percorso_completo_di_una_prenotazione(
    catalogo: Catalogo,
) -> None:
    prenotazione = Prenotazione(
        libro=catalogo.libro("9788800000062"),
        cliente=Cliente(nome="Anna Rossi"),
    )
    for stato in [
        StatoPrenotazione.ORDINATA,
        StatoPrenotazione.ARRIVATA,
        StatoPrenotazione.RITIRATA,
    ]:
        prenotazione.passa_a(stato)
    assert prenotazione.stato == StatoPrenotazione.RITIRATA
    assert not prenotazione.aperta


def test_non_si_ritira_un_libro_non_arrivato(
    catalogo: Catalogo,
) -> None:
    prenotazione = Prenotazione(
        libro=catalogo.libro("9788800000062"),
        cliente=Cliente(nome="Anna Rossi"),
    )
    with pytest.raises(
        TransizioneNonAmmessa,
        match="richiesta non può diventare ritirata",
    ):
        prenotazione.passa_a(StatoPrenotazione.RITIRATA)
    assert prenotazione.stato == StatoPrenotazione.RICHIESTA


def test_scadenza_di_una_prenotazione(
    sessione: Session, catalogo: Catalogo
) -> None:
    prenotazione = Prenotazione(
        libro=catalogo.libro("9788800000062"),
        cliente=Cliente(nome="Anna Rossi"),
    )
    sessione.add(prenotazione)
    assert prenotazione.scadenza(15) is None  # non ancora arrivata
    prenotazione.passa_a(
        StatoPrenotazione.ORDINATA, date(2026, 12, 1)
    )
    prenotazione.passa_a(
        StatoPrenotazione.ARRIVATA, date(2026, 12, 20)
    )
    # si passa all'anno nuovo
    assert prenotazione.scadenza(15) == date(2027, 1, 4)
    sessione.commit()
    assert (
        str(prenotazione)
        == "n. 1  Cuore per Anna Rossi "
           "(arrivata il 20 dicembre 2026)"
    )
