import networkx as nx

def heuristica(a, b, G):
    pos_a = G.nodes[a]['pos']
    pos_b = G.nodes[b]['pos']
    return ((pos_a[0] - pos_b[0]) ** 2 + (pos_a[1] - pos_b[1]) ** 2) ** 0.5

def rota_otimizada(G, origem, destino):
    caminho = nx.astar_path(G, origem, destino, heuristic=lambda a, b: heuristica(a, b, G), weight='weight')
    distancia = nx.path_weight(G, caminho, weight='weight')
    return caminho, distancia
