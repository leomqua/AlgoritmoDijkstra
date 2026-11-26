# Algoritmo de Dijkstra

Implementação didática do algoritmo de Dijkstra em Python usando um grafo
ponderado não direcionado representado por lista de adjacência.

## Como executar

Com Python 3 instalado, execute no terminal:

```text
python grafo.py
```

O programa monta o grafo da atividade da aula e procura o menor caminho de
V1 até V8. Ele exibe a sequência de vértices processados, a distância e o
anterior de cada vértice, o caminho encontrado e seu custo total.

## Como usar

Crie um `Grafo`, adicione arestas com `adicionar_aresta(origem, destino, peso)`
e chame `dijkstra(grafo, origem, destino)`. A função retorna a lista de
processados, o dicionário de distâncias, o dicionário de anteriores e o menor
caminho. Como o grafo é não direcionado, cada aresta adicionada fica acessível
nos dois sentidos.

Dijkstra requer pesos não negativos; a implementação rejeita pesos negativos.

## Integrantes do grupo

- Leonardo Martins