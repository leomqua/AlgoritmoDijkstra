class Grafo:
    """Grafo ponderado não direcionado representado por lista de adjacência."""

    def __init__(self):
        self.adjacencias = {}

    def adicionar_vertice(self, vertice):
        if vertice not in self.adjacencias:
            self.adjacencias[vertice] = []

    def adicionar_aresta(self, origem, destino, peso):
        if peso < 0:
            raise ValueError("O algoritmo de Dijkstra não aceita pesos negativos.")

        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)
        self.adjacencias[origem].append((destino, peso))
        self.adjacencias[destino].append((origem, peso))


def dijkstra(grafo, origem, destino):
    if origem not in grafo.adjacencias:
        raise ValueError(f"O vértice de origem {origem!r} não existe no grafo.")
    if destino not in grafo.adjacencias:
        raise ValueError(f"O vértice de destino {destino!r} não existe no grafo.")

    distancias = {vertice: float("inf") for vertice in grafo.adjacencias}
    anteriores = {vertice: None for vertice in grafo.adjacencias}
    processados = []
    distancias[origem] = 0

    while True:
        atual = min(
            (vertice for vertice in grafo.adjacencias if vertice not in processados),
            key=distancias.get,
            default=None,
        )

        if atual is None or distancias[atual] == float("inf"):
            break
        if atual == destino:
            break

        processados.append(atual)

        for vizinho, peso in grafo.adjacencias[atual]:
            nova_distancia = distancias[atual] + peso
            if nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia
                anteriores[vizinho] = atual

    caminho = []
    if distancias[destino] != float("inf"):
        atual = destino
        while atual is not None:
            caminho.append(atual)
            atual = anteriores[atual]
        caminho.reverse()

    return processados, distancias, anteriores, caminho


def criar_grafo_da_atividade():
    grafo = Grafo()
    arestas = [
        ("V1", "V6", 3),
        ("V1", "V2", 5),
        ("V1", "V3", 2),
        ("V2", "V6", 4),
        ("V2", "V3", 2),
        ("V2", "V7", 4),
        ("V2", "V4", 8),
        ("V6", "V5", 7),
        ("V6", "V7", 15),
        ("V4", "V5", 2),
        ("V5", "V8", 1),
        ("V7", "V8", 3),
    ]

    for origem, destino, peso in arestas:
        grafo.adicionar_aresta(origem, destino, peso)

    return grafo


if __name__ == "__main__":
    grafo = criar_grafo_da_atividade()
    processados, distancias, anteriores, caminho = dijkstra(grafo, "V1", "V8")

    print("Vértices processados:", processados)
    print("\nVértice | Distância | Anterior")
    print("------------------------------")
    for vertice in grafo.adjacencias:
        distancia = distancias[vertice]
        distancia_formatada = "infinito" if distancia == float("inf") else distancia
        anterior = anteriores[vertice] if anteriores[vertice] is not None else "-"
        print(f"{vertice:7} | {distancia_formatada:9} | {anterior}")

    if caminho:
        print("\nMenor caminho:", " -> ".join(caminho))
        print("Custo total:", distancias["V8"])
    else:
        print("\nNão existe caminho entre V1 e V8.")
