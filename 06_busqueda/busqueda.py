"""
Ejercicio 6: Algoritmos de Búsqueda
Implementa búsqueda lineal y binaria (iterativa y recursiva).
"""


def busqueda_lineal(lista: list, objetivo) -> int:
    """Busca objetivo en lista de forma lineal.
    Retorna el índice si existe, -1 si no."""
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1


def busqueda_binaria_iterativa(lista: list, objetivo) -> int:
    izquierda, derecha = 0, len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1


def busqueda_binaria_recursiva(lista, objetivo, izquierda=None, derecha=None):
    if izquierda is None:
        izquierda, derecha = 0, len(lista) - 1
    if izquierda > derecha:
        return -1
    medio = (izquierda + derecha) // 2
    if lista[medio] == objetivo:
        return medio
    elif lista[medio] < objetivo:
        return busqueda_binaria_recursiva(lista, objetivo, medio + 1, derecha)
    else:
        return busqueda_binaria_recursiva(lista, objetivo, izquierda, medio - 1)


def busqueda_lineal_con_ocurrencias(lista: list, objetivo) -> list[int]:
    indices = []
    for i in range(len(lista)):
        if lista[i] == objetivo:
            indices.append(i)
    return indices
