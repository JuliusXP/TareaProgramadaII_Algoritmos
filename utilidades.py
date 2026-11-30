"""Funciones compartidas por todos los problemas."""
import time


def medir_tiempo(funcion, *argumentos):
    """Ejecuta una función y devuelve (resultado, segundos)."""
    inicio = time.perf_counter()
    resultado = funcion(*argumentos)
    return resultado, time.perf_counter() - inicio


def leer_matriz(ruta):
    """Lee una tabla de números: una fila por línea, separados por espacios."""
    with open(ruta, encoding="utf-8") as archivo:
        return [[float(x) for x in linea.split()] 
                for linea in archivo if linea.strip()]


def elegir_tecnica(con_acotamiento=False):
    print("\n1. Greedy\n2. Búsqueda local\n3. Exhaustiva pura")
    if con_acotamiento:
        print("4. Exhaustiva con ramificación y acotamiento")
    print("0. Atrás")
    return input("Técnica").strip()