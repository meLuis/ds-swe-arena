# Teoría — Algoritmos

Un algoritmo correcto termina, respeta sus precondiciones y produce el
resultado del contrato para todos los casos válidos. Antes de programar,
escribe una traza pequeña y una invariante del ciclo.

## Búsqueda binaria

Requiere una secuencia ordenada. Mantiene un intervalo de candidatos y descarta
la mitad después de comparar con el centro. Debes ser consistente sobre si los
límites son inclusivos. Tiempo O(log n), espacio O(1) en versión iterativa.

## Ordenamiento

Selection sort selecciona el menor elemento restante y lo coloca en su
posición; sirve para entender invariantes, aunque cuesta O(n²). El paso de
merge combina dos secuencias ya ordenadas en O(n + m), usando dos índices.

## BFS

Breadth-first search explora por niveles usando una cola. En un grafo no
ponderado, la primera vez que alcanza un nodo ha encontrado una ruta con el
menor número de aristas. Debes registrar visitados para evitar repetir trabajo.
Una cuadrícula es un grafo: cada celda libre es un nodo y sus vecinos son las
celdas ortogonales (arriba, abajo, izquierda, derecha) que existan y no estén
bloqueadas. El número de movimientos es la distancia en aristas. Guarda la
distancia junto con la celda en la cola, o deriva de ir nivel por nivel.

Ejemplo conceptual de recorrido por vecinos:

```python
for neighbor in neighbors[current]:
    if neighbor not in visited:
        visited.add(neighbor)
        queue.append(neighbor)
```

## Qué debes poder explicar

- Precondición e invariante de cada algoritmo.
- Por qué termina.
- Complejidad temporal y espacial.
- Casos vacíos, duplicados, límites y entradas imposibles.
