# Soluzione 17.3: uno scontrino scritto con un modello Jinja2
from jinja2 import Template

modello = Template(
    """{% for riga in righe %}
{{ "%-26s" | format(riga.titolo) }}{{ "%8.2f" | format(riga.prezzo) }}
{% endfor %}
{{ "%-26s" | format("Totale") }}{{ "%8.2f" | format(righe | sum(attribute="prezzo")) }}""",
    trim_blocks=True,
    lstrip_blocks=True,
)

righe = [
    {"titolo": "Cuore", "prezzo": 9.50},
    {"titolo": "I promessi sposi", "prezzo": 12.50},
]
print(modello.render(righe=righe))
