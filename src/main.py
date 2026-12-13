import os
import sys

# Ajuste de rutas
ruta_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ruta_raiz not in sys.path:
    sys.path.append(ruta_raiz)

# Imports de los diferentes módulos
from src.utils.generador_escenarios import (
    GrafoUrbano,
    generar_escenario_basico,
    generar_escenario_capacidad_critica,
    generar_escenario_ruteo_complejo,
    generar_escenario_poda_activa,
    generar_escenario_libre,
    cargar_escenario
)
from src.dp_seleccion import seleccionar_pedidos_dp
from src.mejoras.comparador_voraz import comparar_algoritmos
from src.backtracking_ruta import tsp_backtracking, tsp_sin_poda
from src.mejoras.floyd_warshall import floyd_warshall, imprimir_matriz_distancias

#Selec de escenario
ESCENARIO_ACTIVO = "basico"

ESCENARIOS = {
    "basico":            ("escenario_basico.json",            generar_escenario_basico),
    "capacidad_critica": ("escenario_capacidad_critica.json", generar_escenario_capacidad_critica),
    "ruteo_complejo":    ("escenario_ruteo_complejo.json",    generar_escenario_ruteo_complejo),
    "poda_activa":       ("escenario_poda_activa.json",       generar_escenario_poda_activa),
    "libre":             ("escenario_libre.json",             generar_escenario_libre),
}


def extraer_destinos_unicos(pedidos_seleccionados):
    """
    Función de integración.Convierte una lista de pedidos en un Set de nodos destino únicos.
    """
    return set(p.nodo_destino for p in pedidos_seleccionados if p.nodo_destino != 0)


def construir_grafo_fw(grafo_original, dist_minimas):
    """
    Construye un Grafo Urbano con las distancias mínimas calculadas
    por Floyd-Warshall. 
    """
    V = grafo_original.num_nodos
    grafo_fw = GrafoUrbano(V)
    for i in range(V):
        for j in range(V):
            if i != j and dist_minimas[i][j] != float('inf'):
                grafo_fw.adyacencia[i][j] = dist_minimas[i][j]
    return grafo_fw


def main():
    archivo, generador = ESCENARIOS[ESCENARIO_ACTIVO]
    ruta_json = os.path.join(ruta_raiz, "src","data", "escenarios", archivo)
    os.makedirs(os.path.dirname(ruta_json), exist_ok=True)

    print("Iniciando sistema de enrutamiento...")
    print(f"Escenario cargado: {ESCENARIO_ACTIVO.upper().replace('_', ' ')}")
    generador(ruta_json)

    #Carga de datos y Floyd-Warshall
    capacidad, grafo, pedidos = cargar_escenario(ruta_json)
    print("\n--- PREPROCESADO: FLOYD-WARSHALL ---")
    dist_minimas, siguiente = floyd_warshall(grafo)
    imprimir_matriz_distancias(dist_minimas)

    grafo_fw = construir_grafo_fw(grafo, dist_minimas)

    #Selección
    print("\n--- FASE 2: SELECCIÓN DE PEDIDOS ---")
    beneficio_dp, elegidos = seleccionar_pedidos_dp(capacidad, pedidos)
    print(f"Beneficio máximo obtenido: {beneficio_dp}")
    print(f"Pedidos seleccionados: {[p.id for p in elegidos]}")

    #Comparación Voraz vs DP
    comparar_algoritmos(capacidad, pedidos, beneficio_dp)

    #Ruteo (Backtracking sobre grafo_fw)
    print("\n--- FASE 3: OPTIMIZACIÓN DE RUTAS ---")
    if not elegidos:
        print("No se seleccionaron pedidos. Ruta vacía.")
        return

    nodos_destino = extraer_destinos_unicos(elegidos)
    print(f"Nodos a visitar (sin contar origen 0): {list(nodos_destino)}")

    # TSP CON poda
    mejor_ruta, mejor_dist_ruta, nodos_con_poda = tsp_backtracking(
        grafo_fw, nodos_destino, nodo_origen=0
    )

    # TSP SIN poda
    _, _, nodos_sin_poda = tsp_sin_poda(
        grafo_fw, nodos_destino, nodo_origen=0
    )

    # Resultados de ruteo
    if mejor_dist_ruta == float('inf'):
        print("ALERTA: No existe una ruta válida que conecte todos los destinos.")
    else:
        print(f"Ruta óptima encontrada: {' -> '.join(map(str, mejor_ruta))}")
        print(f"Distancia total de la ruta: {mejor_dist_ruta}")

    # Comparativa de poda 
    print("\n--- COMPARATIVA DE ESTRATEGIAS DE PODA ---")
    print(f"Nodos explorados SIN poda (O(n!)): {nodos_sin_poda}")
    print(f"Nodos explorados CON poda (R&P):   {nodos_con_poda}")
    if nodos_sin_poda > 0:
        reduccion = round((1 - nodos_con_poda / nodos_sin_poda) * 100, 1)
        print(f"Reducción del espacio de búsqueda: {reduccion}%")
    print("-------------------------------------------")


if __name__ == "__main__":
    main()