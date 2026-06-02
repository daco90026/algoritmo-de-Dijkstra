# Daniel Cortes

import heapq

def dijkstra(grafo, inicio):
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[inicio] = 0
    cola_prioridad = [(0, inicio)]
    predecesores = {nodo: None for nodo in grafo}
    
    while cola_prioridad:
        distancia_actual, nodo_actual = heapq.heappop(cola_prioridad)
        
        if distancia_actual > distancias[nodo_actual]:
            continue
            
        for vecino, peso in grafo[nodo_actual].items():
            distancia_total = distancia_actual + peso
            
            if distancia_total < distancias[vecino]:
                distancias[vecino] = distancia_total
                predecesores[vecino] = nodo_actual
                heapq.heappush(cola_prioridad, (distancia_total, vecino))
                
    return distancias, predecesores

if __name__ == "__main__":
    mi_grafo = {
        'A': {'B': 4, 'C': 2},
        'B': {'C': 3, 'D': 2, 'E': 3},
        'C': {'B': 1, 'D': 4, 'E': 5},
        'D': {},
        'E': {'D': 1}
    }
    
    nodos_distancia, rutas = dijkstra(mi_grafo, 'A')
    print("Distancias:", nodos_distancia)