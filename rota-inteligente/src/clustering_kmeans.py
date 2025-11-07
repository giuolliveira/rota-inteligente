import os
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def agrupar_entregas(csv_path, n_clusters=3):
    print("🔹 Iniciando agrupamento de entregas...")

    # Caminho absoluto para a pasta 'outputs'
    pasta_outputs = os.path.join(os.path.dirname(os.path.dirname(__file__)), "outputs")
    os.makedirs(pasta_outputs, exist_ok=True)

    # Ler o CSV
    data = pd.read_csv(csv_path)
    print(f"✅ CSV '{csv_path}' lido ({len(data)} pontos).")

    coords = data[['latitude', 'longitude']]
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    data['cluster'] = kmeans.fit_predict(coords)

    # Criar e salvar gráfico
    plt.scatter(data['longitude'], data['latitude'], c=data['cluster'], cmap='viridis')
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("Agrupamento de Entregas (K-Means)")

    caminho_img = os.path.join(pasta_outputs, "clusters.png")
    plt.savefig(caminho_img)
    plt.close()
    print(f"✅ Imagem de agrupamento salva em: {caminho_img}")

    return data
