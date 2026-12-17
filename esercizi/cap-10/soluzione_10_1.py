# Soluzione 10.1: uno scaffale che risponde a len(), in e for
class Scaffale:
    def __init__(self, nome):
        self.nome = nome
        self.titoli = []

    def metti(self, titolo):
        self.titoli.append(titolo)

    def __len__(self):
        return len(self.titoli)

    def __contains__(self, titolo):
        return titolo in self.titoli

    def __iter__(self):
        return iter(self.titoli)


poesia = Scaffale("Poesia")
poesia.metti("Myricae")
poesia.metti("Canti")
print(f"{poesia.nome}: {len(poesia)} libri")
print("Myricae" in poesia, "Cuore" in poesia)
for titolo in poesia:
    print(f"- {titolo}")
