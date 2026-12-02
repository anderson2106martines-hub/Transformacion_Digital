"""Calcula el promedio de una lista de numeros."""


def calcular_promedio(numeros):
    """Calcula el promedio de una lista de numeros.

    Args:
        numeros (list): Lista de numeros enteros o decimales.

    Returns:
        float: El promedio de los numeros.

    Raises:
        ValueError: Si la lista esta vacia.
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacia")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas = [8, 9.5, 7, 10]
    print("Promedio:", calcular_promedio(notas))
