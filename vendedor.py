"Problema del vendedor viajero."
from utilidades import elegir_tecnica, leer_matriz, medir_tiempo


def longitud_total(tabla, ruta):
    """Suma las distancias de la ruta, incluyendo el regreso a la ciudad de salida."""
    total = 0
    for i in range(len(ruta)):
        origen = ruta[i]
        destino = ruta[(i + 1) % len(ruta)]
        total = total + tabla[origen][destino]
    return total


def es_factible(tabla, ruta):
    """Revisa que exista camino entre cada par de ciudades seguidas (y el regreso)."""
    for i in range(len(ruta)):
        origen = ruta[i]
        destino = ruta[(i + 1) % len(ruta)]
        if tabla[origen][destino] < 0:
            return False
    return True


def greedy(tabla):
    """Desde la ciudad 1 viaja siempre a la ciudad no visitada más cercana."""
    ruta = [0]
    for _ in range(len(tabla) - 1):
        actual = ruta[-1]
        # 1. Buscar la ciudad más cercana que no se ha visitado y tenga camino
        mejor = None
        for ciudad in range(len(tabla)):
            if ciudad not in ruta and tabla[actual][ciudad] >= 0:
                if mejor is None or tabla[actual][ciudad] < tabla[actual][mejor]:
                    mejor = ciudad
        # 2. Si no hay a dónde ir, greedy se quedó sin ruta
        if mejor is None:
            return None
        ruta.append(mejor)

    # 3. Falta el regreso a la ciudad de salida
    if tabla[ruta[-1]][0] < 0:
        return None
    return ruta


def rutas_factibles(tabla, ruta):
    """Genera todas las rutas factibles que empiezan con la ruta parcial dada."""
    ultima = ruta[-1]
    if len(ruta) == len(tabla):
        if tabla[ultima][0] >= 0:
            yield ruta.copy()
        return
    for ciudad in range(len(tabla)):
        if ciudad not in ruta and tabla[ultima][ciudad] >= 0:
            ruta.append(ciudad)
            yield from rutas_factibles(tabla, ruta)
            ruta.pop()


def busqueda_local(tabla):
    """Parte de una ruta factible e invierte tramos (2-opt) mientras mejore."""
    actual = greedy(tabla)
    if actual is None:
        # Greedy no encontró ruta: se toma la primera ruta factible que exista
        actual = next(rutas_factibles(tabla, [0]), None)
    if actual is None:
        return None

    n = len(tabla)
    hubo_mejora = True
    while hubo_mejora:
        hubo_mejora = False
        for a in range(1, n - 1):               # la ciudad 1 se queda en su lugar
            for b in range(a + 1, n):
                vecina = actual[:a] + actual[a:b + 1][::-1] + actual[b + 1:]
                if es_factible(tabla, vecina):
                    if longitud_total(tabla, vecina) < longitud_total(tabla, actual) - 1e-9:
                        actual = vecina
                        hubo_mejora = True
    return actual


def exhaustiva(tabla):
    """Evalúa todas las rutas factibles. Devuelve (mejor, cantidad evaluada)."""
    mejor, mejor_longitud, evaluadas = None, float("inf"), 0
    for candidata in rutas_factibles(tabla, [0]):
        evaluadas += 1
        longitud = longitud_total(tabla, candidata)
        if longitud < mejor_longitud:
            mejor, mejor_longitud = candidata, longitud
    return mejor, evaluadas


def cota_vendedor(tabla, ruta):
    """Mínimo que falta recorrer: la última ciudad y cada pendiente deben salir por algún camino."""
    pendientes = []
    for ciudad in range(len(tabla)):
        if ciudad not in ruta:
            pendientes.append(ciudad)
    destinos = pendientes + [0]

    total = 0
    for origen in [ruta[-1]] + pendientes:
        mejor = None
        for destino in destinos:
            if destino != origen and tabla[origen][destino] >= 0:
                if mejor is None or tabla[origen][destino] < mejor:
                    mejor = tabla[origen][destino]
        if mejor is None:
            return float("inf")         # una ciudad no tiene salida: la rama no sirve
        total = total + mejor
    return total


def explorar_vendedor(tabla, ruta, recorrido, estado):
    """Avanza ciudad por ciudad y descarta las ramas cuya cota no baja la mejor longitud."""
    ultima = ruta[-1]
    # 1. Ruta completa: se evalúa si hay camino de regreso
    if len(ruta) == len(tabla):
        if tabla[ultima][0] >= 0:
            estado["evaluadas"] += 1
            if recorrido + tabla[ultima][0] < estado["valor"]:
                estado["mejor"], estado["valor"] = ruta.copy(), recorrido + tabla[ultima][0]
        return
    # 2. Si ni en el mejor caso se mejora la mejor solución, se poda la rama
    if recorrido + cota_vendedor(tabla, ruta) >= estado["valor"] - 1e-9:
        estado["podadas"] += 1
        return
    # 3. Probar cada ciudad no visitada que tenga camino
    for ciudad in range(len(tabla)):
        if ciudad not in ruta and tabla[ultima][ciudad] >= 0:
            ruta.append(ciudad)
            explorar_vendedor(tabla, ruta, recorrido + tabla[ultima][ciudad], estado)
            ruta.pop()


def ramificacion_acotamiento(tabla):
    """Exhaustiva con ramificación y acotamiento. Devuelve (mejor, evaluadas, podadas)."""
    inicial = busqueda_local(tabla)     # primera cota (puede no existir ruta factible)
    valor = float("inf") if inicial is None else longitud_total(tabla, inicial)
    estado = {"mejor": inicial, "valor": valor, "evaluadas": 0, "podadas": 0}
    explorar_vendedor(tabla, [0], 0, estado)
    return estado["mejor"], estado["evaluadas"], estado["podadas"]


def resolver():
    try:
        tabla = leer_matriz(input("Archivo de datos: ").strip())
    except (OSError, ValueError) as error:
        print(f"No se pudo leer el archivo: {error}")
        return
    if len(tabla) < 2 or any(len(fila) != len(tabla) for fila in tabla):
        print("La tabla debe ser de tamaño N x N con al menos 2 ciudades.")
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

        if solucion is None:
            print("\nNo se encontró una ruta factible.")
        else:
            print("\nSolución encontrada:")
            print("  Ruta: " + " -> ".join(str(ciudad + 1) for ciudad in solucion + [solucion[0]]))
            print(f"Longitud total: {longitud_total(tabla, solucion):g}")
        print(f"Tiempo: {segundos:.6f} s")
        if evaluadas is not None:
            print(f"Soluciones evaluadas: {evaluadas}")
        if podadas is not None:
            print(f"Ramas podadas: {podadas}")