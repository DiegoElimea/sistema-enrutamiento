def resolver_mochila_voraz(capacidad, pedidos):
    """
    Resuelve el problema de selección de pedidos usando una heurística voraz.
    Criterio: Mayor Beneficio/Peso.
    """
    pedidos_ordenados = sorted(
        pedidos, 
        key=lambda p: (p.beneficio / p.peso) if p.peso > 0 else 0, 
        reverse=True
    )
    
    beneficio_total = 0
    capacidad_restante = capacidad
    pedidos_seleccionados = []

    for p in pedidos_ordenados:
        if p.peso <= capacidad_restante:
            beneficio_total += p.beneficio
            capacidad_restante -= p.peso
            pedidos_seleccionados.append(p)
            
    return beneficio_total, pedidos_seleccionados

def comparar_algoritmos(capacidad, pedidos, beneficio_dp):
    """
    Función para imprimir la comparativa entre DP y Voraz.
    """
    beneficio_voraz, seleccion_voraz = resolver_mochila_voraz(capacidad, pedidos)
    
    print("\n--- COMPARATIVA DE ALGORITMOS DE SELECCIÓN ---")
    print(f"Beneficio Óptimo (Programación Dinámica): {beneficio_dp}")
    print(f"Beneficio Heurístico (Voraz):             {beneficio_voraz}")
    print(f"Pérdida de beneficio:                     {beneficio_dp - beneficio_voraz}")
    print("----------------------------------------------")