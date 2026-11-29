"""Problema de la mochila (cada elemento se toma una vez o ninguna)."""
from utilidades import leer_matriz, medir_tiempo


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


def resolver():
    try:
        datos = leer_matriz(input("Archivo de datos: ").strip())
        capacidad = datos[0][0]
        pesos = datos[1]
        beneficios = datos[2]
    except (OSError, ValueError, IndexError) as error:
        print(f"No se pudo leer el archivo: {error}")
        return
    if len(pesos) != len(beneficios) or any(p <= 0 for p in pesos):
        print("Debe haber un beneficio por elemento y pesos mayores que 0.")
        return

    # Por ahora solo está greedy
    elegidos, segundos = medir_tiempo(greedy, capacidad, pesos, beneficios)

    peso_total = 0
    beneficio_total = 0
    print("\nElementos elegidos (greedy):")
    for i in elegidos:
        print(f"  Elemento {i + 1}: peso {pesos[i]:g}, beneficio {beneficios[i]:g}")
        peso_total += pesos[i]
        beneficio_total += beneficios[i]
    print(f"Peso total: {peso_total:g} de {capacidad:g}")
    print(f"Beneficio total: {beneficio_total:g}")
    print(f"Tiempo: {segundos:.6f} s")