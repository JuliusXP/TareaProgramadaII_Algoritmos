================================================================================
Tarea Programada 2 - Técnicas de Búsqueda
CI-0116 Análisis de Algoritmos y Estructuras de Datos
================================================================================

Fecha de creación: 28-11-2026
Autores: Sebastian Arroyo Marin - C5L364
	 Julián F. Vargas Redondo - C4K773

--------------------------------------------------------------------------------
1. DESCRIPCIÓN
--------------------------------------------------------------------------------

Programa de consola en Python que resuelve cuatro problemas mediante técnicas
de búsqueda:

- Asignación 1 a 1: asigna N elementos con N elementos buscando la mayor
  ganancia.
- Distribución de un recurso: reparte hasta N unidades entre M elementos
  buscando la mayor ganancia.
- Mochila: escoge elementos (cada uno una sola vez) buscando el mayor
  beneficio sin superar la capacidad.
- Vendedor: busca la ruta más corta que visita cada ciudad una vez y regresa
  a la ciudad 1.

Técnicas disponibles:

- Greedy (los cuatro problemas).
- Búsqueda local (los cuatro problemas).
- Búsqueda exhaustiva pura (los cuatro problemas).
- Búsqueda exhaustiva con ramificación y acotamiento (asignación, mochila y
  vendedor).

Para cada búsqueda se muestra el tiempo que tarda. En las dos búsquedas
exhaustivas se muestra además la cantidad de soluciones evaluadas.

--------------------------------------------------------------------------------
2. CONTENIDO
--------------------------------------------------------------------------------

- main.py: Menú principal para escoger el problema.

- utilidades.py: Funciones compartidas para leer los datos, medir el tiempo y
mostrar el menú de técnicas.

- asignacion.py: Módulo del problema de asignación 1 a 1.

- distribucion.py: Módulo del problema de distribución de un recurso.

- mochila.py: Módulo del problema de la mochila.

- vendedor.py: Módulo del problema del vendedor.

- asignacion_ejemplo.txt, distribucion_ejemplo.txt, mochila_ejemplo.txt y
vendedor_ejemplo.txt: Datos de ejemplo para cada problema.

- README.txt: Este manual de instrucciones.

--------------------------------------------------------------------------------
3. REQUISITOS Y COMPILACIÓN
--------------------------------------------------------------------------------

Requiere Python 3.6 o superior. No necesita compilación ni instalar
bibliotecas adicionales.

Para comprobar la versión instalada:
  python3 --version        (Linux / macOS)
  python --version         (Windows)

--------------------------------------------------------------------------------
4. USO Y EJEMPLOS DE EJECUCIÓN
--------------------------------------------------------------------------------

Desde la carpeta del proyecto:
  python3 main.py (Linux / macOS)
  python main.py (Windows)

Pasos:
  1. Escoger el problema:
       1 = Asignación 1 a 1
       2 = Distribución de un recurso
       3 = Mochila
       4 = Vendedor
       0 = Salir
  2. Escribir el nombre o la ruta del archivo de datos.
  3. Escoger la técnica:
       1 = Greedy
       2 = Búsqueda local
       3 = Exhaustiva pura
       4 = Exhaustiva con ramificación y acotamiento (no disponible en
           distribución)
       0 = Atrás (regresa al menú principal)

Después de cada búsqueda se puede escoger otra técnica para los mismos datos.

Formato general de los archivos: números separados por espacios. Las líneas en
blanco se ignoran y los decimales se escriben con punto.

Los elementos y ciudades se muestran numerados desde 1.

--- Asignación 1 a 1 (opción 1) ---

Formato: tabla de N x N. El número en la fila i y columna j es la ganancia de
asignar el elemento i al elemento j.

asignacion_ejemplo.txt:
    10 9 1
    9 1 1
    1 1 5

Resultado esperado: greedy obtiene una ganancia de 16. Las otras tres
técnicas obtienen 23.

--- Distribución de un recurso (opción 2) ---

Formato:
  * Primera línea: cantidad N de unidades del recurso (entero >= 0).
  * Siguientes líneas: tabla con filas de 0 a N unidades y una columna por
    cada uno de los M elementos. Cada número es la ganancia de dar esa
    cantidad de unidades a ese elemento.

distribucion_ejemplo.txt (4 unidades, 3 elementos):
    4
    0 0 0
    5 4 3
    9 7 6
    12 9 8
    14 10 9

Resultado esperado: las tres técnicas obtienen una ganancia de 16. Pueden
mostrar repartos distintos con la misma ganancia.

--- Mochila (opción 3) ---

Formato:
  * Línea 1: capacidad de la mochila (>= 0).
  * Línea 2: peso de cada elemento (mayor que 0).
  * Línea 3: beneficio de cada elemento, en el mismo orden que los pesos.

mochila_ejemplo.txt (capacidad 10, 4 elementos):
    10
    5 4 6 3
    10 40 30 50

Resultado esperado: las cuatro técnicas escogen los elementos 2 y 4, con peso
7 y beneficio 90.

--- Vendedor (opción 4) ---

Formato: tabla de N x N (N >= 2). El número en la fila i y columna j es la
longitud del camino de la ciudad i a la ciudad j. Un número negativo (por
ejemplo, -1) indica que no existe camino. Las distancias de los caminos
existentes deben ser mayores o iguales a 0. La diagonal no se utiliza.

vendedor_ejemplo.txt (4 ciudades):
    0 10 -1 20
    10 0 35 25
    -1 35 0 30
    20 25 30 0

Resultado esperado: greedy no encuentra una ruta factible. Las otras tres
técnicas obtienen la ruta 1 -> 2 -> 3 -> 4 -> 1, con longitud 95.

--------------------------------------------------------------------------------
5. NOTAS TÉCNICAS
--------------------------------------------------------------------------------

- Greedy y búsqueda local no garantizan encontrar la solución óptima.

- Las búsquedas exhaustivas encuentran la solución óptima, si existe, pero su
  tiempo puede crecer muy rápido al aumentar el tamaño del problema.

- En distribución se permite dejar unidades del recurso sin repartir.

- En mochila se leen los pesos además de los beneficios, y cada elemento se
  incluye completo o no se incluye. La cota de ramificación y acotamiento
  permite fracciones únicamente para estimar el máximo beneficio posible.

- En el vendedor, greedy puede no hallar una ruta aunque sí exista, porque no
  retrocede. En ese caso, la búsqueda local parte de la primera ruta factible
  que encuentre mediante una búsqueda con retroceso, la cual puede tardar
  mucho en casos grandes.

- Ramificación y acotamiento usa como primera cota la solución de la búsqueda
  local. Por eso puede reportar 0 soluciones evaluadas: ninguna rama llegó a
  una solución completa que fuera necesario evaluar, y la solución inicial no
  se incluye en el contador. El tiempo reportado sí incluye calcularla.

- Los tiempos varían según la computadora y cada ejecución.