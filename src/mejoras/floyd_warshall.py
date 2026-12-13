def floyd_warshall(grafo):
    """
    Algoritmo de Floyd-Warshall 
    Calcula las distancias mínimas entre todos los pares de nodos del grafo.

    """
    V = grafo.num_nodos

    dist = [[grafo.get_distancia(i, j) for j in range(V)] for i in range(V)]


    siguiente = [[None] * V for _ in range(V)]
    for i in range(V):
        for j in range(V):
            if i != j and dist[i][j] != float('inf'):
                siguiente[i][j] = j

    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    nueva_dist = dist[i][k] + dist[k][j]
                    if nueva_dist < dist[i][j]:
                        dist[i][j] = nueva_dist
                        siguiente[i][j] = siguiente[i][k]

    return dist, siguiente


def reconstruir_camino(siguiente, origen, destino):
    """
    Reconstruye el camino mínimo entre origen y destino
    usando la matriz 'siguiente' generada por Floyd-Warshall.
    """
    if siguiente[origen][destino] is None:
        return []
    camino = [origen]
    while origen != destino:
        origen = siguiente[origen][destino]
        camino.append(origen)
    return camino


def imprimir_matriz_distancias(dist):
    V = len(dist)
    print("\n--- MATRIZ DE DISTANCIAS MÍNIMAS (Floyd-Warshall) ---")
    encabezado = "     " + "  ".join(f"N{j:02d}" for j in range(V))
    print(encabezado)
    for i in range(V):
        fila = f"N{i:02d} |"
        for j in range(V):
            if dist[i][j] == float('inf'):
                fila += "  INF"
            else:
                fila += f" {dist[i][j]:4.1f}"
        print(fila)
    print("-----------------------------------------------------")