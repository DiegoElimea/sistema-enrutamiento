# Sistema de enrutamiento

Sistema de optimización logística para una empresa de reparto. Resuelve dos problemas encadenados:

1. **Qué pedidos cargar.** El vehículo tiene una capacidad limitada, así que se eligen los pedidos que maximizan el beneficio sin superar el peso permitido (problema de la mochila 0/1, resuelto con programación dinámica).
2. **Qué ruta seguir.** Con los pedidos elegidos, se busca la ruta más corta que visita todos los destinos y vuelve al almacén (problema del viajante, resuelto con backtracking y ramificación y poda).

## Algoritmos

| Fase | Algoritmo | Complejidad temporal |
|---|---|---|
| Preprocesado | Floyd-Warshall: distancias mínimas entre todos los pares de nodos | O(V³) |
| Selección de pedidos | Mochila 0/1 con programación dinámica y reconstrucción de la solución | O(N·W) |
| Comparación | Algoritmo voraz por ratio beneficio/peso, frente a la solución óptima | O(N log N) |
| Ruteo | Backtracking con poda por distancia acumulada y por cota inferior | O(N!) en el peor caso |

La ciudad se modela como un grafo ponderado y la ruta se calcula sobre las distancias mínimas que devuelve Floyd-Warshall, de modo que el backtracking trabaja sobre destinos y no calle a calle.

## Resultados

- La programación dinámica obtiene siempre el beneficio óptimo y supera al algoritmo voraz en 4 de los 5 escenarios.
- La poda reduce el espacio de búsqueda del ruteo entre un 20 % y un **98,1 %** según el escenario: en el más grande se exploran 255 nodos en lugar de 13.700.

## Estructura

```
src/
├── main.py                      # Punto de entrada: ejecuta las tres fases sobre un escenario
├── dp_seleccion.py              # Mochila 0/1 con programación dinámica
├── backtracking_ruta.py         # Ruteo con backtracking, con y sin poda
├── mejoras/
│   ├── floyd_warshall.py        # Caminos mínimos entre todos los pares de nodos
│   └── comparador_voraz.py      # Heurística voraz para comparar con la solución óptima
├── utils/
│   └── generador_escenarios.py  # Clases Pedido y GrafoUrbano; generación y carga de escenarios JSON
├── data/escenarios/             # Cinco escenarios de prueba en JSON
└── test/                        # Tests unitarios de la selección y del ruteo
```

## Ejecución

Requiere Python 3.10 o superior y no usa librerías externas.

```bash
python src/main.py
```

El escenario se elige con la variable `ESCENARIO_ACTIVO` de `src/main.py`: `basico`, `capacidad_critica`, `ruteo_complejo`, `poda_activa` o `libre`.

## Tests

```bash
python -m unittest src/test/test_dp.py src/test/test_backtracking.py -v
```
