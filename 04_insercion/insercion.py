"""
Ejercicio 4: Inserción en Listas
Inserción al inicio, final, en posición n y en lista ordenada.
"""


def insertar_al_inicio(lista: list, valor) -> list:
    """Retorna nueva lista con valor insertado al inicio."""
    return [valor] + lista


def insertar_al_final(lista: list, valor) -> list:
    """Retorna nueva lista con valor insertado al final."""
    return lista + [valor]


def insertar_en_posicion(lista, valor, posicion):
    if posicion < 0:
        posicion = len(lista) + posicion
    if posicion < 0:
        posicion = 0
    if posicion > len(lista):
        posicion = len(lista)
    return lista[:posicion] + [valor] + lista[posicion:]


def insertar_ordenado(lista: list, valor) -> list:
    """Inserta valor en lista ordenada (ascendente) manteniendo el orden."""
    lista = lista + [valor]
    lista.sort()
    return lista


def insertar_varios(lista: list, valores: list, posicion: int) -> list:
    if posicion < 0:
        posicion = 0
    elif posicion > len(lista):
        posicion = len(lista)
    return lista[:posicion] + valores + lista[posicion:]