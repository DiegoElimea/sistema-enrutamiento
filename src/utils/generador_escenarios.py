import json
import os

class Pedido:
    def __init__(self, id_pedido: int, peso: int, beneficio: int, nodo_destino: int):
        self.id = id_pedido
        self.peso = peso
        self.beneficio = beneficio
        self.nodo_destino = nodo_destino

    def to_dict(self):
        return {"id": self.id, "peso": self.peso, "beneficio": self.beneficio, "nodo_destino": self.nodo_destino}

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"], data["peso"], data["beneficio"], data["nodo_destino"])
    
    #Metodos de conversion a diccionario, preparamos el objeto Pedido, o el que sea en otros metodos similares, para ser exportado a JSON
    

class GrafoUrbano:
    
    def __init__(self, num_nodos: int):
        self.num_nodos = num_nodos

        # Diccionario de diccionarios: adyacencia[u][v] = distancia
        self.adyacencia = {i: {} for i in range(num_nodos)}

    def agregar_arista(self, origen: int, destino: int, distancia: float):
        self.adyacencia[origen][destino] = distancia
        self.adyacencia[destino][origen] = distancia

    def get_distancia(self, origen: int, destino: int) -> float:
        # Devuelve la distancia entre dos nodos. O(1)
        if origen == destino:
            return 0.0
        return self.adyacencia[origen].get(destino, float('inf'))

    def to_dict(self):
        # Serializamos adyacencia: convertimos claves int a str para JSON
        serial = {}
        for nodo, vecinos in self.adyacencia.items():
            serial[str(nodo)] = {
                str(v): (d if d != float('inf') else "INF")
                for v, d in vecinos.items()
            }
        return {"num_nodos": self.num_nodos, "adyacencia": serial}

    @classmethod
    def from_dict(cls, data):
        grafo = cls(data["num_nodos"])
        for nodo_str, vecinos in data["adyacencia"].items():
            nodo = int(nodo_str)
            for v_str, dist in vecinos.items():
                grafo.adyacencia[nodo][int(v_str)] = (
                    float('inf') if dist == "INF" else dist
                )
        return grafo
def generar_escenario_basico(filepath: str):
    grafo = GrafoUrbano(4)
    
    grafo.agregar_arista(0, 1, 10.5)
    grafo.agregar_arista(0, 2, 5.0)
    grafo.agregar_arista(0, 3, 8.0) 
    
    grafo.agregar_arista(1, 3, 4.0)
    grafo.agregar_arista(2, 3, 7.0)

    pedidos = [
        Pedido(1, 2, 200, 3), 
        Pedido(2, 3, 50, 2),
        Pedido(3, 1, 20, 3), 
        Pedido(4, 3, 80, 1), 
        Pedido(5, 2, 30, 2)
    ]
    
    escenario = {
        "capacidad_camion": 5, 
        "grafo": grafo.to_dict(), 
        "pedidos": [p.to_dict() for p in pedidos]
    }
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(escenario, f, indent=4)

def cargar_escenario(filepath: str):
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data["capacidad_camion"], GrafoUrbano.from_dict(data["grafo"]), [Pedido.from_dict(p) for p in data["pedidos"]]

def generar_escenario_capacidad_critica(filepath: str):
    """
    Escenario 2: Capacidad Crítica.
    """
    grafo = GrafoUrbano(5)
    grafo.agregar_arista(0, 1, 6.0)
    grafo.agregar_arista(0, 2, 4.0)
    grafo.agregar_arista(0, 3, 7.0)
    grafo.agregar_arista(0, 4, 5.0)
    grafo.agregar_arista(1, 2, 3.0)
    grafo.agregar_arista(2, 3, 2.0)
    grafo.agregar_arista(3, 4, 4.0)

    
    pedidos = [
        Pedido(1, 1,  60, 1),   
        Pedido(2, 3,  90, 2),  
        Pedido(3, 2,  70, 3),   
        Pedido(4, 3,  80, 4),   
        Pedido(5, 2,  70, 1),   
        Pedido(6, 1,  30, 2),   
        Pedido(7, 2,  50, 3),   
        Pedido(8, 3,  40, 4),   
    ]

    escenario = {
        "capacidad_camion": 10,
        "grafo": grafo.to_dict(),
        "pedidos": [p.to_dict() for p in pedidos]
    }
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(escenario, f, indent=4)

def generar_escenario_ruteo_complejo(filepath: str):
    """
    Escenario 3: Ruteo Complejo.

    """
    grafo = GrafoUrbano(7)
    # Red densa: casi todos los nodos conectados entre si
    grafo.agregar_arista(0, 1, 10.0)
    grafo.agregar_arista(0, 2, 11.0)
    grafo.agregar_arista(0, 3, 10.5)
    grafo.agregar_arista(0, 4, 12.0)
    grafo.agregar_arista(0, 5, 9.5)
    grafo.agregar_arista(0, 6, 11.5)
    grafo.agregar_arista(1, 2, 5.0)
    grafo.agregar_arista(1, 3, 4.5)
    grafo.agregar_arista(1, 4, 6.0)
    grafo.agregar_arista(1, 5, 5.5)
    grafo.agregar_arista(2, 3, 5.0)
    grafo.agregar_arista(2, 4, 4.5)
    grafo.agregar_arista(2, 6, 6.0)
    grafo.agregar_arista(3, 4, 5.0)
    grafo.agregar_arista(3, 5, 4.0)
    grafo.agregar_arista(4, 5, 5.5)
    grafo.agregar_arista(4, 6, 4.0)
    grafo.agregar_arista(5, 6, 5.0)

    pedidos = [
        Pedido(1, 2, 100, 1),
        Pedido(2, 3, 120, 2),
        Pedido(3, 2,  80, 3),
        Pedido(4, 4, 150, 4),
        Pedido(5, 3,  90, 5),
        Pedido(6, 2, 110, 6),
    ]

    escenario = {
        "capacidad_camion": 15,
        "grafo": grafo.to_dict(),
        "pedidos": [p.to_dict() for p in pedidos]
    }
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(escenario, f, indent=4)
    
def generar_escenario_poda_activa(filepath: str):
    """
    Escenario 4: Poda Activa.
   
    """
    grafo = GrafoUrbano(6)
    #Grafo Disperso
    grafo.agregar_arista(0, 1, 8.0)
    grafo.agregar_arista(0, 3, 6.0)
    grafo.agregar_arista(1, 2, 5.0)
    grafo.agregar_arista(1, 4, 9.0)
    grafo.agregar_arista(2, 3, 4.0)
    grafo.agregar_arista(2, 5, 7.0)
    grafo.agregar_arista(3, 4, 3.0)
    grafo.agregar_arista(4, 5, 6.0)
    

    pedidos = [
        Pedido(1, 3, 150, 1),
        Pedido(2, 2,  80, 2),
        Pedido(3, 4, 200, 3),
        Pedido(4, 2, 100, 4),
        Pedido(5, 3, 120, 5),
    ]

    escenario = {
        "capacidad_camion": 12,
        "grafo": grafo.to_dict(),
        "pedidos": [p.to_dict() for p in pedidos]
    }
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(escenario, f, indent=4)

def generar_escenario_libre(filepath: str):
    """
    Escenario 5: Libre/Realista.
   
    """
    grafo = GrafoUrbano(8)
    grafo.agregar_arista(0, 1, 3.5)
    grafo.agregar_arista(0, 2, 5.0)
    grafo.agregar_arista(0, 3, 4.0)
    grafo.agregar_arista(0, 4, 6.5)
    grafo.agregar_arista(0, 5, 7.0)
    grafo.agregar_arista(0, 6, 5.5)
    grafo.agregar_arista(0, 7, 8.0)
    # Calles entre zonas
    grafo.agregar_arista(1, 2, 2.5)
    grafo.agregar_arista(1, 3, 3.0)
    grafo.agregar_arista(2, 4, 4.0)
    grafo.agregar_arista(2, 5, 3.5)
    grafo.agregar_arista(3, 4, 2.0)
    grafo.agregar_arista(3, 6, 4.5)
    grafo.agregar_arista(4, 5, 2.5)
    grafo.agregar_arista(4, 7, 3.0)
    grafo.agregar_arista(5, 6, 3.5)
    grafo.agregar_arista(6, 7, 2.0)

    pedidos = [
        Pedido(1,  2, 180, 1),
        Pedido(2,  3, 220, 2),
        Pedido(3,  1,  90, 3),
        Pedido(4,  4, 310, 4),
        Pedido(5,  2, 150, 5),
        Pedido(6,  3, 200, 6),
        Pedido(7,  1,  80, 7),
        Pedido(8,  4, 270, 3),
        Pedido(9,  2, 130, 1),
        Pedido(10, 3, 190, 6),
    ]

    escenario = {
        "capacidad_camion": 18,
        "grafo": grafo.to_dict(),
        "pedidos": [p.to_dict() for p in pedidos]
    }
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(escenario, f, indent=4)