"""Problema de distribución de un recurso.

Archivo de datos: la primera línea trae la cantidad inicial del recurso (N)
y luego viene la tabla de ganancias con filas 0..N y una columna por elemento
(1..M). La entrada [i][j] es la ganancia de asignar i unidades al elemento j.
Una solución es factible si reparte como máximo N unidades en total.
"""
from utilidades import elegir_tecnica, leer_matriz, medir_tiempo


def ganancia_total(tabla, asignacion):
    """Suma la ganancia de las unidades que recibe cada elemento."""
    total = 0
    for elemento in range(len(asignacion)):
        unidades = asignacion[elemento]
        total = total + tabla[unidades][elemento]
    return total


def greedy(tabla, cantidad):
    """Entrega las unidades de una en una al elemento que más ganancia extra produce."""
    elementos = len(tabla[0])
    asignacion = [0] * elementos

    for _ in range(cantidad):
        # 1. Buscar el elemento al que una unidad más le sube más la ganancia
        mejor, mejor_extra = None, 0
        for elemento in range(elementos):
            extra = tabla[asignacion[elemento] + 1][elemento] - tabla[asignacion[elemento]][elemento]
            if extra > mejor_extra:
                mejor, mejor_extra = elemento, extra

        # 2. Si ninguna unidad más mejora la ganancia, se deja de repartir
        if mejor is None:
            break
        asignacion[mejor] = asignacion[mejor] + 1

    return asignacion


def vecinos(asignacion, cantidad):
    """Crea las soluciones que están a un cambio de la actual."""
    elementos = len(asignacion)
    libres = cantidad - sum(asignacion)

    lista = []
    # 1. Dar una unidad libre a un elemento
    if libres > 0:
        for elemento in range(elementos):
            copia = asignacion.copy()
            copia[elemento] += 1
            lista.append(copia)
    # 2. Quitarle una unidad a un elemento
    for elemento in range(elementos):
        if asignacion[elemento] > 0:
            copia = asignacion.copy()
            copia[elemento] -= 1
            lista.append(copia)
    # 3. Mover una unidad de un elemento a otro
    for origen in range(elementos):
        if asignacion[origen] > 0:
            for destino in range(elementos):
                if destino != origen:
                    copia = asignacion.copy()
                    copia[origen] -= 1
                    copia[destino] += 1
                    lista.append(copia)
    return lista


def busqueda_local(tabla, cantidad):
    """Parte de greedy y pasa a un vecino mientras haya mejora."""
    actual = greedy(tabla, cantidad)
    hubo_mejora = True

    while hubo_mejora:
        hubo_mejora = False
        for vecino in vecinos(actual, cantidad):
            if ganancia_total(tabla, vecino) > ganancia_total(tabla, actual) + 1e-9:
                actual = vecino
                hubo_mejora = True
                break  # volver a empezar desde la nueva solución

    return actual


def distribuciones(elementos, restante):
    """Genera todas las formas factibles de repartir hasta 'restante' unidades."""
    if elementos == 0:
        yield []
        return
    for unidades in range(restante + 1):
        for resto in distribuciones(elementos - 1, restante - unidades):
            yield [unidades] + resto


def exhaustiva(tabla, cantidad):
    """Evalúa todas las distribuciones factibles. Devuelve (mejor, cantidad evaluada)."""
    mejor, mejor_ganancia, evaluadas = None, float("-inf"), 0
    for candidata in distribuciones(len(tabla[0]), cantidad):
        evaluadas += 1
        ganancia = ganancia_total(tabla, candidata)
        if ganancia > mejor_ganancia:
            mejor, mejor_ganancia = candidata, ganancia
    return mejor, evaluadas


def resolver():
    try:
        datos = leer_matriz(input("Archivo de datos: ").strip())
        cantidad = datos[0][0]
        tabla = datos[1:]
    except (OSError, ValueError, IndexError) as error:
        print(f"No se pudo leer el archivo: {error}")
        return
    if cantidad < 0 or cantidad != int(cantidad):
        print("La cantidad del recurso debe ser un entero mayor o igual a 0.")
        return
    cantidad = int(cantidad)
    if len(tabla) < cantidad + 1 or any(len(fila) != len(tabla[0]) for fila in tabla):
        print("La tabla debe tener las filas 0..N y todas con la misma cantidad de columnas.")
        return

    tecnica = elegir_tecnica()
    evaluadas = None
    if tecnica == "1":
        solucion, segundos = medir_tiempo(greedy, tabla, cantidad)
    elif tecnica == "2":
        solucion, segundos = medir_tiempo(busqueda_local, tabla, cantidad)
    elif tecnica == "3":
        (solucion, evaluadas), segundos = medir_tiempo(exhaustiva, tabla, cantidad)
    else:
        print("Opción inválida.")
        return

    print("\nSolución encontrada:")
    for elemento, unidades in enumerate(solucion):
        print(f"  Elemento {elemento + 1}: {unidades} unidades (ganancia {tabla[unidades][elemento]:g})")
    print(f"Unidades repartidas: {sum(solucion)} de {cantidad}")
    print(f"Ganancia total: {ganancia_total(tabla, solucion):g}")
    print(f"Tiempo: {segundos:.6f} s")
    if evaluadas is not None:
        print(f"Soluciones evaluadas: {evaluadas}")
