import os
import sys

# Ajusta o caminho para conseguir importar os arquivos da pasta src
sys.path.append(os.path.dirname(__file__))

from grafo import criar_grafo
from busca_aestrela import rota_otimizada
from clustering_kmeans import agrupar_entregas

import matplotlib.pyplot as plt
import networkx as nx

import matplotlib.pyplot as plt
import networkx as nx
import os

print("🚀 Iniciando projeto Rota Inteligente...")

# 1️⃣ Criar grafo
try:
    G = criar_grafo("data/entregas.csv")
    print("✅ Grafo criado com sucesso!")
except Exception as e:
    print(f"❌ ERRO ao criar o grafo: {e}")
    exit()

# 2️⃣ Executar K-Means
dados = agrupar_entregas("data/entregas.csv")
if dados is None:
    print("❌ ERRO: Agrupamento falhou. Verifique o arquivo CSV.")
    exit()

# 3️⃣ Exibir resultado dos clusters
print("\n📦 Entregas agrupadas por cluster:")
print(dados[['bairro', 'cluster']])

# 4️⃣ Calcular rota otimizada entre dois pontos
origem = 1
destino = 6
try:
    caminho, distancia = rota_otimizada(G, origem, destino)
    print(f"\n🚴 Melhor rota de {origem} até {destino}: {caminho}")
    print(f"📏 Distância total: {distancia:.4f}")
except Exception as e:
    print(f"❌ ERRO ao calcular rota: {e}")
    exit()

# 5️⃣ Gerar imagem da rota
try:
    # Caminho absoluto para outputs
    pasta_outputs = os.path.join(os.path.dirname(os.path.dirname(__file__)), "outputs")
    os.makedirs(pasta_outputs, exist_ok=True)

    pos = nx.get_node_attributes(G, 'pos')
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=600)
    path_edges = list(zip(caminho, caminho[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2)
    plt.title("Rota Otimizada (A*)")

    caminho_saida = os.path.join(pasta_outputs, "mapa_rotas.png")
    plt.savefig(caminho_saida)
    plt.close()
    print(f"✅ Imagem da rota salva em: {caminho_saida}")
except Exception as e:
    print(f"❌ ERRO ao salvar imagem da rota: {e}")
