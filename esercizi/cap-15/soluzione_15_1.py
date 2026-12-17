# Soluzione 15.1: quanti giorni mancano a Natale
from datetime import date


def giorni_a_natale(giorno):
    """I giorni da giorno al prossimo
    25 dicembre; zero se è Natale."""
    natale = date(giorno.year, 12, 25)
    # dopo Natale si conta il Natale dell'anno dopo
    if giorno > natale:
        natale = date(giorno.year + 1, 12, 25)
    return (natale - giorno).days


for giorno in [
    date(2026, 12, 17),
    date(2026, 12, 25),
    date(2026, 12, 26),
    date(2027, 3, 1),
]:
    print(giorno, giorni_a_natale(giorno))
