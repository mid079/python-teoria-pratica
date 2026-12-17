# fusi_orari.py: lo stesso istante, in due fusi orari
from datetime import datetime
from zoneinfo import ZoneInfo

ROMA = ZoneInfo("Europe/Rome")
UTC = ZoneInfo("UTC")

chiusura = datetime(2026, 12, 17, 19, 30, tzinfo=ROMA)     # le 19:30 a Roma
print(chiusura)
print(chiusura.astimezone(UTC))                            # lo stesso istante, in UTC

notte = datetime(2026, 12, 18, 0, 30, tzinfo=ROMA)         # mezzanotte e mezza a Roma
print(notte.date(), notte.astimezone(UTC).date())          # a Roma è già il 18

estate = datetime(2026, 7, 17, 19, 30, tzinfo=ROMA)
print(estate.astimezone(UTC))                              # d'estate la differenza è di due ore
