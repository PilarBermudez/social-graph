# administracion del Max-Heap utilizando heapq y pesos negativos

import heapq


def insertar(heap, peso, candidato):
    heapq.heappush(heap, (-peso, candidato))


def extraer_maximo(heap):
    if heap:
        peso, candidato = heapq.heappop(heap)
        return candidato, -peso

    return None


def esta_vacio(heap):
    return len(heap) == 0
