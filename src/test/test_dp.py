import sys
import os
import unittest

# Desde src/test/ subimos DOS niveles para llegar a la raíz del proyecto
ruta_raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ruta_raiz not in sys.path:
    sys.path.append(ruta_raiz)
from src.dp_seleccion import seleccionar_pedidos_dp
from src.utils.generador_escenarios import Pedido


class TestDPSeleccion(unittest.TestCase):

    def test_escenario_basico(self):
        pedidos = [
            Pedido(1, 2, 200, 3),
            Pedido(2, 3, 50, 2),
            Pedido(3, 1, 20, 3),
            Pedido(4, 3, 80, 1),
            Pedido(5, 2, 30, 2),
        ]
        beneficio, elegidos = seleccionar_pedidos_dp(5, pedidos)
        self.assertEqual(beneficio, 280)
        ids = sorted(p.id for p in elegidos)
        self.assertEqual(ids, [1, 4])

    def test_beneficio_maximo_correcto(self):
        pedidos = [
            Pedido(1, 2, 6, 1),
            Pedido(2, 2, 10, 2),
            Pedido(3, 3, 12, 3),
        ]
        beneficio, _ = seleccionar_pedidos_dp(5, pedidos)
        self.assertEqual(beneficio, 22)

    def test_capacidad_cero(self):
        pedidos = [Pedido(1, 2, 100, 1), Pedido(2, 3, 200, 2)]
        beneficio, elegidos = seleccionar_pedidos_dp(0, pedidos)
        self.assertEqual(beneficio, 0)
        self.assertEqual(len(elegidos), 0)

    def test_sin_pedidos(self):
        beneficio, elegidos = seleccionar_pedidos_dp(10, [])
        self.assertEqual(beneficio, 0)
        self.assertEqual(len(elegidos), 0)

    def test_no_supera_capacidad(self):
        pedidos = [
            Pedido(1, 3, 150, 1),
            Pedido(2, 2, 80, 2),
            Pedido(3, 4, 200, 3),
            Pedido(4, 2, 100, 4),
            Pedido(5, 3, 120, 5),
        ]
        capacidad = 12
        _, elegidos = seleccionar_pedidos_dp(capacidad, pedidos)
        peso_total = sum(p.peso for p in elegidos)
        self.assertLessEqual(peso_total, capacidad)


if __name__ == "__main__":
    unittest.main(verbosity=2)