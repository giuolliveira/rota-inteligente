import networkx as nx
import pandas as pd
import itertools

def criar_grafo(csv_path):
    data = pd.read_csv(csv_path)
    G = nx.Graph()

    for _, row in data.iterrows():
        G.add_node(row['id'], bairro=row['bairro'], pos=(row['latitude'], row['longitude']))

    for (i, row1), (j, row2) in itertools.combinations(data.iterrows(), 2):
        distancia = ((row1['latitude'] - row2['latitude'])**2 + (row1['longitude'] - row2['longitude'])**2) ** 0.5
        G.add_edge(row1['id'], row2['id'], weight=distancia)

    return G
