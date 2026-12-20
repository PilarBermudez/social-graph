# este modulo se encarga de conectar la cerradura transitiva con el calculo de pesos y el heap

from cerradura import cerradura_transitiva
from heap_max import insertar, extraer_maximo, esta_vacio

def encontrar_candidatos(grafo, usuario):
    alcanzables = cerradura_transitiva(grafo, usuario)

    amigos_directos = grafo[usuario]

    candidatos = alcanzables - amigos_directos - {usuario}

    return candidatos


def calcular_peso(grafo, usuario, candidato):
    amigos_comunes = grafo[usuario] & grafo[candidato]

    return len(amigos_comunes)


def recomendar_amigos(grafo, usuario, top=3):
    heap = []

    candidatos = encontrar_candidatos(grafo, usuario)

    for candidato in candidatos:
        peso = calcular_peso(grafo, usuario, candidato)

        if peso > 0:
            insertar(heap, peso, candidato)

    recomendaciones = []

    while not esta_vacio(heap) and len(recomendaciones) < top:
        recomendaciones.append(extraer_maximo(heap))

    return recomendaciones
