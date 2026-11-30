"""Problema de la mochila (cada elemento se toma una vez o ninguna)."""
from utilidades import elegir_tecnica, leer_matriz, medir_tiempo


def greedy(capacidad, pesos, beneficios):
    """Prueba los elementos de mayor a menor beneficio por unidad de peso."""
    elegidos = []
    revisados = []
    espacio_libre = capacidad

    for _ in range(len(pesos)):
        # 1. Buscar el mejor elemento que aún no se ha revisado
        mejor = None
        for i in range(len(pesos)):
            if i not in revisados:
                if mejor is None or beneficios[i] / pesos[i] > beneficios[mejor] / pesos[mejor]:
                    mejor = i
        revisados.append(mejor)

        # 2. Si cabe, meterlo en la mochila
        if pesos[mejor] <= espacio_libre:
            elegidos.append(mejor)
            espacio_libre = espacio_libre - pesos[mejor]

    return elegidos

def sumar(valores, elegidos):
    """Suma los pesos o los beneficios de los elementos elegidos."""
    total = 0
    for i in elegidos:
        total = total + valores[i]
    return total


def vecinos(cantidad, elegidos):
    """Crea las soluciones que están a un cambio de la actual."""
    afuera = []
    for i in range(cantidad):
        if i not in elegidos:
            afuera.append(i)

    lista = []
    # 1. Meter uno
    for nuevo in afuera:
        lista.append(elegidos + [nuevo])
    # 2. Sacar uno
    for viejo in elegidos:
        copia = elegidos.copy()
        copia.remove(viejo)
        lista.append(copia)
    # 3. Cambiar uno por otro
    for viejo in elegidos:
        for nuevo in afuera:
            copia = elegidos.copy()
            copia.remove(viejo)
            copia.append(nuevo)
            lista.append(copia)
    return lista


def busqueda_local(capacidad, pesos, beneficios):
    """Parte de greedy y pasa a un vecino mientras haya mejora."""
    actual = greedy(capacidad, pesos, beneficios)
    hubo_mejora = True

    while hubo_mejora:
        hubo_mejora = False
        for vecino in vecinos(len(pesos), actual):
            cabe = sumar(pesos, vecino) <= capacidad
            mejora = sumar(beneficios, vecino) > sumar(beneficios, actual) + 1e-9
            if cabe and mejora:
                actual = vecino
                hubo_mejora = True
                break  # volver a empezar desde la nueva solución

    return actual

def exhaustiva(capacidad, pesos, beneficios):
    """Prueba los 2^N subconjuntos. Devuelve (mejor, cantidad evaluada)."""
    cantidad = len(pesos)
    mejor = []
    evaluadas = 0

    for numero in range(2 ** cantidad):
        # Los bits del número dicen cuáles elementos entran (1) y cuáles no (0)
        candidata = []
        resto = numero
        for i in range(cantidad):
            if resto % 2 == 1:
                candidata.append(i)
            resto = resto // 2
        evaluadas = evaluadas + 1

        cabe = sumar(pesos, candidata) <= capacidad
        if cabe and sumar(beneficios, candidata) > sumar(beneficios, mejor):
            mejor = candidata

    return mejor, evaluadas

def subconjuntos_factibles(pesos, capacidad, posicion, elegidos):
    """Genera todos los grupos de elementos que caben en la mochila."""
    if posicion == len(pesos):
        yield elegidos.copy()
        return
    # 1. No meter el elemento
    yield from subconjuntos_factibles(pesos, capacidad, posicion + 1, elegidos)
    # 2. Meterlo, solo si cabe
    if pesos[posicion] <= capacidad:
        elegidos.append(posicion)
        yield from subconjuntos_factibles(pesos, capacidad - pesos[posicion], posicion + 1, elegidos)
        elegidos.pop()


def exhaustiva(capacidad, pesos, beneficios):
    """Evalúa todos los grupos factibles. Devuelve (mejor, cantidad evaluada)."""
    mejor, mejor_beneficio, evaluadas = None, float("-inf"), 0
    for candidata in subconjuntos_factibles(pesos, capacidad, 0, []):
        evaluadas += 1
        beneficio = sumar(beneficios, candidata)
        if beneficio > mejor_beneficio:
            mejor, mejor_beneficio = candidata, beneficio
    return mejor, evaluadas


def cota_mochila(orden, capacidad, pesos, beneficios, posicion):
    """Beneficio máximo posible con los elementos que faltan, permitiendo partirlos."""
    total = 0
    for k in range(posicion, len(orden)):
        i = orden[k]
        if beneficios[i] <= 0:
            break
        if pesos[i] <= capacidad:
            total = total + beneficios[i]
            capacidad = capacidad - pesos[i]
        else:
            total = total + beneficios[i] * capacidad / pesos[i]
            break
    return total


def explorar_mochila(orden, capacidad, pesos, beneficios, posicion, elegidos, beneficio, estado):
    """Decide elemento por elemento y descarta las ramas cuya cota no supera el mejor beneficio."""
    # 1. Solución completa: se evalúa
    if posicion == len(orden):
        estado["evaluadas"] += 1
        if beneficio > estado["valor"]:
            estado["mejor"], estado["valor"] = elegidos.copy(), beneficio
        return
    # 2. Si ni en el mejor caso se supera la mejor solución, se poda la rama
    if beneficio + cota_mochila(orden, capacidad, pesos, beneficios, posicion) <= estado["valor"] + 1e-9:
        estado["podadas"] += 1
        return
    i = orden[posicion]
    # 3. Meter el elemento, solo si cabe
    if pesos[i] <= capacidad:
        elegidos.append(i)
        explorar_mochila(orden, capacidad - pesos[i], pesos, beneficios, posicion + 1,
                         elegidos, beneficio + beneficios[i], estado)
        elegidos.pop()
    # 4. No meter el elemento
    explorar_mochila(orden, capacidad, pesos, beneficios, posicion + 1, elegidos, beneficio, estado)


def ramificacion_acotamiento(capacidad, pesos, beneficios):
    """Exhaustiva con ramificación y acotamiento. Devuelve (mejor, evaluadas, podadas)."""
    inicial = busqueda_local(capacidad, pesos, beneficios)     # primera cota
    estado = {"mejor": inicial, "valor": sumar(beneficios, inicial), "evaluadas": 0, "podadas": 0}
    # Se revisan primero los elementos de mayor beneficio por unidad de peso
    orden = sorted(range(len(pesos)), key=lambda i: beneficios[i] / pesos[i], reverse=True)
    explorar_mochila(orden, capacidad, pesos, beneficios, 0, [], 0, estado)
    return estado["mejor"], estado["evaluadas"], estado["podadas"]


def resolver():
    try:
        datos = leer_matriz(input("Archivo de datos: ").strip())
        capacidad = datos[0][0]
        pesos = datos[1]
        beneficios = datos[2]
    except (OSError, ValueError, IndexError) as error:
        print(f"No se pudo leer el archivo: {error}")
        return
    if len(pesos) != len(beneficios) or any(p <= 0 for p in pesos) or capacidad < 0:
        print("Debe haber un beneficio por elemento, pesos mayores que 0 y capacidad no negativa.")
        return

    while True:
        tecnica = elegir_tecnica(True)
        if tecnica == "0":
            break
        evaluadas, podadas = None, None
        if tecnica == "1":
            elegidos, segundos = medir_tiempo(greedy, capacidad, pesos, beneficios)
        elif tecnica == "2":
            elegidos, segundos = medir_tiempo(busqueda_local, capacidad, pesos, beneficios)
        elif tecnica == "3":
            (elegidos, evaluadas), segundos = medir_tiempo(exhaustiva, capacidad, pesos, beneficios)
        elif tecnica == "4":
            (elegidos, evaluadas, podadas), segundos = medir_tiempo(ramificacion_acotamiento, capacidad, pesos, beneficios)
        else:
            print("Opción inválida.")
            continue

        print("\nElementos elegidos:")
        for i in sorted(elegidos):
            print(f"  Elemento {i + 1}: peso {pesos[i]:g}, beneficio {beneficios[i]:g}")
        print(f"Peso total: {sumar(pesos, elegidos):g} de {capacidad:g}")
        print(f"Beneficio total: {sumar(beneficios, elegidos):g}")
        print(f"Tiempo: {segundos:.6f} s")
        if evaluadas is not None:
            print(f"Soluciones evaluadas: {evaluadas}")
        if podadas is not None:
            print(f"Ramas podadas: {podadas}")
