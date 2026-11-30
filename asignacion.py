from itertools import permutations

from utilidades import elegir_tecnica, leer_matriz, medir_tiempo


def ganancia_total(tabla, solucion):
    total = 0
    for fila in range(len(solucion)):
        columna = solucion[fila]
        total = total + tabla[fila][columna]
    return total


def greedy(tabla):
    solucion = []
    for fila in range(len(tabla)):
        mejor = None
        for columna in range(len(tabla)):
            if columna not in solucion:     # ¿está libre?
                if mejor is None or tabla[fila][columna] > tabla[fila][mejor]:
                    mejor = columna
        solucion.append(mejor)
    return solucion


def busqueda_local(tabla):
    """Parte de la solución greedy e intercambia parejas mientras mejore."""
    solucion = greedy(tabla)
    n = len(tabla)
    hubo_mejora = True
    while hubo_mejora:
        hubo_mejora = False
        for a in range(n):
            for b in range(a + 1, n):
                ja, jb = solucion[a], solucion[b]
                cambio = (tabla[a][jb] + tabla[b][ja] - tabla[a][ja] - tabla[b][jb])
                if cambio > 1e-9:
                    solucion[a], solucion[b] = jb, ja
                    hubo_mejora = True
    return solucion


def exhaustiva(tabla):
    """Evalúa las N! permutaciones. Devuelve (mejor, cantidad evaluada)."""
    mejor, mejor_ganancia, evaluadas = None, float("-inf"), 0
    for candidata in permutations(range(len(tabla))):
        evaluadas += 1
        ganancia = ganancia_total(tabla, candidata)
        if ganancia > mejor_ganancia:
            mejor, mejor_ganancia = list(candidata), ganancia
    return mejor, evaluadas


def cota_asignacion(tabla, solucion):
    """Ganancia máxima posible de las filas que faltan, sin cuidar que choquen entre sí."""
    total = 0
    for fila in range(len(solucion), len(tabla)):
        mejor = None
        for columna in range(len(tabla)):
            if columna not in solucion:
                if mejor is None or tabla[fila][columna] > mejor:
                    mejor = tabla[fila][columna]
        total = total + mejor
    return total


def explorar_asignacion(tabla, solucion, ganancia, estado):
    """Asigna fila por fila y descarta las ramas cuya cota no supera la mejor ganancia."""
    # 1. Solución completa: se evalúa
    if len(solucion) == len(tabla):
        estado["evaluadas"] += 1
        if ganancia > estado["valor"]:
            estado["mejor"], estado["valor"] = solucion.copy(), ganancia
        return
    # 2. Si ni en el mejor caso se supera la mejor solución, se poda la rama
    if ganancia + cota_asignacion(tabla, solucion) <= estado["valor"] + 1e-9:
        estado["podadas"] += 1
        return
    # 3. Probar cada columna libre para la siguiente fila
    fila = len(solucion)
    for columna in range(len(tabla)):
        if columna not in solucion:
            solucion.append(columna)
            explorar_asignacion(tabla, solucion, ganancia + tabla[fila][columna], estado)
            solucion.pop()


def ramificacion_acotamiento(tabla):
    """Exhaustiva con ramificación y acotamiento. Devuelve (mejor, evaluadas, podadas)."""
    inicial = busqueda_local(tabla)     # primera cota: la mejor solución que ya se conoce
    estado = {"mejor": inicial, "valor": ganancia_total(tabla, inicial), "evaluadas": 0, "podadas": 0}
    explorar_asignacion(tabla, [], 0, estado)
    return estado["mejor"], estado["evaluadas"], estado["podadas"]


def resolver():
    try:
        tabla = leer_matriz(input("Archivo de datos: ").strip())
    except (OSError, ValueError) as error:
        print(f"No se pudo leer el archivo: {error}")
        return
    if not tabla or any(len(fila) != len(tabla) for fila in tabla):
        print("La tabla debe ser de tamaño N x N.")
        return

    while True:
        tecnica = elegir_tecnica(True)
        if tecnica == "0":
            break
        evaluadas, podadas = None, None
        if tecnica == "1":
            solucion, segundos = medir_tiempo(greedy, tabla)
        elif tecnica == "2":
            solucion, segundos = medir_tiempo(busqueda_local, tabla)
        elif tecnica == "3":
            (solucion, evaluadas), segundos = medir_tiempo(exhaustiva, tabla)
        elif tecnica == "4":
            (solucion, evaluadas, podadas), segundos = medir_tiempo(ramificacion_acotamiento, tabla)
        else:
            print("Opción inválida.")
            continue

        print("\nSolución encontrada:")
        for i, j in enumerate(solucion):
            print(f"  Elemento {i + 1} -> {j + 1} (ganancia {tabla[i][j]:g})")
        print(f"Ganancia total: {ganancia_total(tabla, solucion):g}")
        print(f"Tiempo: {segundos:.6f} s")
        if evaluadas is not None:
            print(f"Soluciones evaluadas: {evaluadas}")
        if podadas is not None:
            print(f"Ramas podadas: {podadas}")