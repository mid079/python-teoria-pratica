# jinja_base.py: un modello di pagina, riempito con i dati
from jinja2 import Template

modello = Template(
    """<h1>{{ titolo }}</h1>
<ul>
{% for libro in libri %}
  <li>{{ libro.titolo }}{% if libro.copie == 0 %} (da ordinare){% endif %}</li>
{% endfor %}
</ul>
<p>{{ libri | length }} libri</p>""",
    trim_blocks=True,
    lstrip_blocks=True,
)

libri = [
    {"titolo": "Cuore", "copie": 4},
    {"titolo": "I Malavoglia", "copie": 0},
]
print(modello.render(titolo="Il catalogo", libri=libri))
