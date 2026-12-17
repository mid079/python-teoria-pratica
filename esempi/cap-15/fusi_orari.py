# fusi_orari.py: lo stesso istante, in due fusi orari
from datetime import datetime
from zoneinfo import ZoneInfo

ROMA = ZoneInfo("Europe/Rome")
UTC = ZoneInfo("UTC")

# le 19:30 a Roma
chiusura = datetime(2026, 12, 17, 19, 30, tzinfo=ROMA)
print(chiusura)
print(chiusura.astimezone(UTC))  # lo stesso istante, in UTC

# mezzanotte e mezza a Roma
notte = datetime(2026, 12, 18, 0, 30, tzinfo=ROMA)
# a Roma è già il 18
print(notte.date(), notte.astimezone(UTC).date())

estate = datetime(2026, 7, 17, 19, 30, tzinfo=ROMA)
print(estate.astimezone(UTC))  # d'estate la differenza è di due ore
