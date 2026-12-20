# representacion del grafo mediante diccionario

grafo = {
    "Alice": {"Bob", "Charlie"},
    "Bob": {"Alice", "Charlie", "David"},
    "Charlie": {"Alice", "Bob", "David"},
    "David": {"Bob", "Charlie", "Eve"},
    "Eve": {"David", "Frank"},
    "Frank": {"Eve", "George"},
    "George": {"Frank"}
}


def obtener_amigos(usuario):
    return grafo.get(usuario, set())
