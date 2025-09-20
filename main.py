"""
main.py
Algoritmo de Dijkstra para encontrar la ruta más corta
entre UNIMINUTO Calle 80 y UNIMINUTO sede Perdomo, usando
puntos reales de la ciudad de Bogotá.
"""

import heapq
from typing import Dict, List, Tuple, Optional

# Tipo de dato para el grafo: {nodo: [(vecino, distancia_km), ...]}
Graph = Dict[str, List[Tuple[str, float]]]

def dijkstra(grafo: Graph, inicio: str, destino: str) -> Tuple[List[str], float]:
    """Devuelve el camino más corto y su distancia total."""
    dist = {nodo: float('inf') for nodo in grafo}
    dist[inicio] = 0.0
    previo: Dict[str, Optional[str]] = {nodo: None for nodo in grafo}
    cola: List[Tuple[float, str]] = [(0.0, inicio)]

    while cola:
        distancia_actual, nodo_actual = heapq.heappop(cola)
        if nodo_actual == destino:
            break
        for vecino, peso in grafo[nodo_actual]:
            nueva_dist = distancia_actual + float(peso)
            if nueva_dist < dist[vecino]:
                dist[vecino] = nueva_dist
                previo[vecino] = nodo_actual
                heapq.heappush(cola, (nueva_dist, vecino))

    # Reconstruir el camino más corto
    camino = []
    n = destino
    while n is not None:
        camino.append(n)
        n = previo[n]
    camino.reverse()
    return camino, dist[destino]

def sample_graph() -> Graph:
    """
    Grafo con puntos de Bogotá basados en la ruta
    UNIMINUTO Calle 80 → Av. Boyacá → Kennedy → Bosa → Perdomo.
    Las distancias son aproximadas en kilómetros.
    """
    return {
        "UNIMINUTO Calle 80": [("Av.Boyaca", 2.5), ("Centro", 8.0)],
        "Av.Boyaca": [("Boyaca_PrimeroMayo", 8.0), ("Kennedy", 6.5)],
        "Kennedy": [("Bosa", 4.0)],
        "Boyaca_PrimeroMayo": [("Bosa", 5.0)],  # ruta alterna
        "Bosa": [("Perdomo", 3.5)],
        "Centro": [("Perdomo", 10.0)],          # ruta alternativa más larga
        "Perdomo": []
    }

if __name__ == "__main__":
    grafo = sample_graph()
    # Origen y destino
    inicio = "UNIMINUTO Calle 80"
    destino = "Perdomo"

    camino, distancia = dijkstra(grafo, inicio, destino)
    print("Camino más corto:", " -> ".join(camino))
    print(f"Distancia total aproximada: {distancia} km")
