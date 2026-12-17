# Soluzione 18.4: pandas e il Python puro del
# capitolo 11 danno lo stesso incasso mese per mese
from decimal import Decimal

from capoverso.report import leggi_vendite, venduto_per_mese
from capoverso.statistiche import (
    FILE_STORICO,
    incasso_per_mese,
    leggi_storico,
)
from prova import apri_motore


def test_stesso_incasso() -> None:
    con_pandas = venduto_per_mese(leggi_vendite(apri_motore()))
    in_python = incasso_per_mese(list(leggi_storico(FILE_STORICO)))
    for (mese, incasso), (mese_11, incasso_11) in zip(
        con_pandas["incasso"].items(), in_python.items()
    ):
        assert str(mese) == mese_11
        assert Decimal(str(round(incasso, 2))) == incasso_11
