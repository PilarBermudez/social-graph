# se implementa la cerradura transitiva mediante DFS

def cerradura_transitiva(grafo, usuario):
    visitados = set()
    pendientes = [usuario]

    while pendientes:
        actual = pendientes.pop()

        if actual not in visitados:
            visitados.add(actual)

            for vecino in grafo[actual]:
                if vecino not in visitados:
                    pendientes.append(vecino)

    return visitados
