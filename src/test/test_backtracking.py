import sys
import os
import unittest

# Desde src/test/ subimos DOS niveles para llegar a la raíz del proyecto
ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ruta_raiz not in sys.path:
    sys.path.append(ruta_raiz)

from src.backtracking_ruta import tsp_backtracking, tsp_sin_poda
from src.utils.generador_escenarios import GrafoUrbano


class TestBacktrackingRuta(unittest.TestCase):

    def setUp(self):
        self.grafo = GrafoUrbano(4)
        self.grafo.agregar_arista(0, 1, 10.5)
        self.grafo.agregar_arista(0, 2, 5.0)
        self.grafo.agregar_arista(0, 3, 8.0)
        self.grafo.agregar_arista(1, 3, 4.0)
        self.grafo.agregar_arista(2, 3, 7.0)

    def test_ruta_empieza_y_termina_en_origen(self):
        ruta, _, _ = tsp_backtracking(self.grafo, {1, 3})
        self.assertEqual(ruta[0], 0)
        self.assertEqual(ruta[-1], 0)

    def test_ruta_visita_todos_los_nodos(self):
        nodos = {1, 3}
        ruta, _, _ = tsp_backtracking(self.grafo, nodos)
        for nodo in nodos:
            self.assertIn(nodo, ruta)

    def test_distancia_escenario_basico(self):
        _, distancia, _ = tsp_backtracking(self.grafo, {1, 3})
        self.assertAlmostEqual(distancia, 22.5)

    def test_poda_explora_menos_nodos(self):
        grafo = GrafoUrbano(7)
        aristas = [
            (0, 1, 10.0), (0, 2, 11.0), (0, 3, 10.5), (0, 4, 12.0), (0, 5, 9.5), (0, 6, 11.5),
            (1, 2, 5.0), (1, 3, 4.5), (1, 4, 6.0), (1, 5, 5.5),
            (2, 3, 5.0), (2, 4, 4.5), (2, 6, 6.0),
            (3, 4, 5.0), (3, 5, 4.0), (4, 5, 5.5), (4, 6, 4.0), (5, 6, 5.0)
        ]
        for o, d, w in aristas:
            grafo.agregar_arista(o, d, w)

        nodos = {1, 2, 4, 5, 6}
        _, _, nodos_con = tsp_backtracking(grafo, nodos)
        _, _, nodos_sin = tsp_sin_poda(grafo, nodos)

        self.assertLessEqual(nodos_con, nodos_sin)

    def test_ambos_encuentran_misma_distancia_optima(self):
        _, dist_con, _ = tsp_backtracking(self.grafo, {1, 3})
        _, dist_sin, _ = tsp_sin_poda(self.grafo, {1, 3})
        self.assertAlmostEqual(dist_con, dist_sin)

    def test_nodo_unico(self):
        ruta, distancia, _ = tsp_backtracking(self.grafo, {3})
        self.assertEqual(len(ruta), 3)
        self.assertAlmostEqual(distancia, 16.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)