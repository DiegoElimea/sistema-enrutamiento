def tsp_backtracking(grafo, nodos_a_visitar, nodo_origen=0):
    """
    Encuentra la ruta más corta para visitar un conjunto de nodos y volver al origen.
    Utiliza Backtracking explícito con dos estrategias de poda 
    """
    mejor_distancia = [float('inf')]
    mejor_ruta = []
    nodos_explorados = [0]

    nodos_lista = list(nodos_a_visitar)

    def calcular_lower_bound(nodo_actual, no_visitados):
       
        bound = 0
        opciones_actual = [
            grafo.get_distancia(nodo_actual, v)
            for v in no_visitados
            if grafo.get_distancia(nodo_actual, v) != float('inf')
        ]
        if opciones_actual:
            bound += min(opciones_actual)

        for nodo in no_visitados:
            destinos = list(no_visitados - {nodo}) + [nodo_origen]
            opciones = [
                grafo.get_distancia(nodo, d)
                for d in destinos
                if grafo.get_distancia(nodo, d) != float('inf')
            ]
            if opciones:
                bound += min(opciones)
        return bound

    def backtrack(nodo_actual, visitados, ruta_actual, distancia_acumulada):
        nonlocal mejor_ruta
        nodos_explorados[0] += 1
        no_visitados = nodos_a_visitar - visitados

        if distancia_acumulada >= mejor_distancia[0]:
            return

        if no_visitados:
            lb = calcular_lower_bound(nodo_actual, no_visitados)
            if distancia_acumulada + lb >= mejor_distancia[0]:
                return

        if not no_visitados:
            dist_retorno = grafo.get_distancia(nodo_actual, nodo_origen)
            dist_total = distancia_acumulada + dist_retorno
            if dist_total < mejor_distancia[0]:
                mejor_distancia[0] = dist_total
                mejor_ruta = list(ruta_actual) + [nodo_origen]
            return

        for destino in nodos_lista:
            if destino not in visitados:
                dist_tramo = grafo.get_distancia(nodo_actual, destino)
                if dist_tramo != float('inf'):
                    visitados.add(destino)
                    ruta_actual.append(destino)
                    backtrack(destino, visitados, ruta_actual,
                              distancia_acumulada + dist_tramo)
                    ruta_actual.pop()
                    visitados.remove(destino)

    backtrack(nodo_origen, set(), [nodo_origen], 0.0)
    return mejor_ruta, mejor_distancia[0], nodos_explorados[0]


def tsp_sin_poda(grafo, nodos_a_visitar, nodo_origen=0):
    """
    TSP con Backtracking sin poda.
    Explora todas las soluciones 
    """
    mejor_distancia = [float('inf')]
    mejor_ruta = []
    nodos_explorados = [0]

    nodos_lista = list(nodos_a_visitar)

    def backtrack(nodo_actual, visitados, ruta_actual, distancia_acumulada):
        nonlocal mejor_ruta
        nodos_explorados[0] += 1
        no_visitados = nodos_a_visitar - visitados

        if not no_visitados:
            dist_retorno = grafo.get_distancia(nodo_actual, nodo_origen)
            dist_total = distancia_acumulada + dist_retorno
            if dist_total < mejor_distancia[0]:
                mejor_distancia[0] = dist_total
                mejor_ruta = list(ruta_actual) + [nodo_origen]
            return

        for destino in nodos_lista:
            if destino not in visitados:
                dist_tramo = grafo.get_distancia(nodo_actual, destino)
                if dist_tramo != float('inf'):
                    visitados.add(destino)
                    ruta_actual.append(destino)
                    backtrack(destino, visitados, ruta_actual,
                              distancia_acumulada + dist_tramo)
                    ruta_actual.pop()
                    visitados.remove(destino)

    backtrack(nodo_origen, set(), [nodo_origen], 0.0)
    return mejor_ruta, mejor_distancia[0], nodos_explorados[0]