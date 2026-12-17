# Soluzione 20.3: il messaggio del report con
# un secondo allegato, il grafico dell'incasso
from email.message import EmailMessage
from io import BytesIO

import matplotlib.style

from capoverso.grafici import FILE_STILE, grafico_incasso
from capoverso.posta import componi_email
from capoverso.report import leggi_vendite, venduto_per_mese
from prova import apri_motore


def email_con_grafico(testo: str, allegato: bytes) -> EmailMessage:
    messaggio = componi_email(
        "report@capoverso.example",
        "libraia@capoverso.example",
        "Report con grafico",
        testo,
        allegato,
        "vendite.xlsx",
    )
    matplotlib.style.use(FILE_STILE)
    vendite = leggi_vendite(apri_motore())
    figura = grafico_incasso(venduto_per_mese(vendite), 2025)
    immagine = BytesIO()
    # senza un nome di file, il formato va detto
    figura.savefig(immagine, format="png")
    messaggio.add_attachment(
        immagine.getvalue(),
        maintype="image",
        subtype="png",
        filename="incasso.png",
    )
    return messaggio


if __name__ == "__main__":
    for parte in email_con_grafico(
        "Il report.", b"dati"
    ).iter_parts():
        print(parte.get_content_type(), parte.get_filename())
