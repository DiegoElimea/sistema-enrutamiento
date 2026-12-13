def seleccionar_pedidos_dp(capacidad, pedidos):
    """Implementacion del Algoritmo de la Mochila 0/1 , con trazabilidad."""
    n = len(pedidos)
    dp = [[0 for _ in range(capacidad + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacidad + 1):
            if pedidos[i-1].peso <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w - pedidos[i-1].peso] + pedidos[i-1].beneficio)
            else:
                dp[i][w] = dp[i-1][w]

    resultado = []
    #lista de pedidos resultantes, q forman el conjunto optimo de pedidos
    w = capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            resultado.append(pedidos[i-1])
            w -= pedidos[i-1].peso
    
    return dp[n][capacidad], resultado