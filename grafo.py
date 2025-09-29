import networkx as nx 

grafo = nx.Graph()

arestas = [
    ("Piracicaba","Americana",30),
    ("Piracicaba","Capivari",32),
    ("Piracicaba","Tietê",35),
    ("Americana","Sumaré",18),
    ("Americana","Paulínia",22),
    ("Sumaré","Campinas",23),
    ("Paulínia","Campinas",25),
    ("Capivari","Monte Mor",15),
    ("Monte Mor","Campinas",22),
    ("Capivari","Tietê",30),
    ("Capivari","Salto",25),
    ("Indaiatuba","Salto",20),
    ("Indaiatuba","Campinas",20),
    ("Tietê","Porto Feliz",30),
    ("Porto Feliz","Boituva",12),
    ("Porto Feliz","Itu",12),
    ("Salto","Itu",10),
    ("Itu","Sorocaba",8),
    ("Boituva","Sorocaba",23),
    ("Boituva","Tatuí",17),
    ("Tatuí","Tietê",25)
]

for u, v, w in arestas: 
  grafo.add_edge(u, v, weight=w) # adiciona as arestas ao grafo (u e v = nós, w = peso)
