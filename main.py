
from grafo import grafo
from recomendaciones import recomendar_amigos


def main():
    usuario = "Alice"

    recomendaciones = recomendar_amigos(grafo, usuario)

    print(f"\nRecomendaciones para {usuario}:")

    if not recomendaciones:
        print("No hay recomendaciones disponibles.")
    else:
        for candidato, peso in recomendaciones:
            print(f"{candidato}: {peso} amigos en comun")


if __name__ == "__main__":
    main()
