# Soluzione 20.4: il messaggio ha tre
# parti, e il grafico è un PNG vero
from soluzione_20_3 import email_con_grafico


def test_email_con_grafico() -> None:
    parti = list(
        email_con_grafico("Il report.", b"dati").iter_parts()
    )
    assert [parte.get_content_type() for parte in parti] == [
        "text/plain", "application/octet-stream", "image/png"]
    immagine = parti[2].get_content()
    # la firma di ogni file PNG
    assert immagine[:8] == b"\x89PNG\r\n\x1a\n"
