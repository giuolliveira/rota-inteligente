# 🚚 Rota Inteligente: Otimização de Entregas com IA

## 🎯 Descrição do Problema
A empresa **Sabor Express** enfrenta atrasos nas entregas por falta de rotas otimizadas.  
Este projeto usa **Inteligência Artificial** para sugerir **as melhores rotas** e **agrupar entregas próximas**, reduzindo custos e tempo.

---

## 🧩 Algoritmos Utilizados
- **A\*** → busca heurística para encontrar a rota mais curta.
- **K-Means** → agrupamento de entregas em zonas próximas.
- **NetworkX** → representação do grafo da cidade.
- **Matplotlib** → geração de gráficos e mapas.

---

## 📊 Resultados
- Rota mais curta gerada entre dois pontos.
- Agrupamento visual dos bairros por proximidade.

Arquivos de saída:
- `outputs/mapa_rotas.png`
- `outputs/clusters.png`

---

## 🧭 Como Executar
```bash
pip install -r requirements.txt
python src/main.py

