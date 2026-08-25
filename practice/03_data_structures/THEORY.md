# Teoría — Estructuras de datos

Una estructura de datos define cómo se organizan valores y qué operaciones son
eficientes. Primero identifica la invariante; después implementa operaciones.

## Stack

Una pila sigue LIFO: el último elemento que entra es el primero que sale.
`push`, `pop` y `peek` deben operar sobre el mismo extremo. Se usa en parsing,
historial, backtracking y llamadas recursivas.

## Queue

Una cola sigue FIFO: el primero que entra es el primero que sale. Añadir y
retirar deberían ser O(1). En Python, retirar repetidamente el índice cero de
una lista cuesta O(n), porque desplaza los elementos restantes. `deque` ofrece
operaciones eficientes en ambos extremos.

## Linked list

Una lista enlazada guarda nodos con un valor y una referencia al siguiente.
Insertar al inicio es O(1); buscar por valor o índice es O(n). Si mantienes
`head` y `tail`, debes actualizar ambos correctamente al pasar entre lista
vacía, un nodo y varios nodos.

Ejemplo conceptual de nodo:

```python
class Node:
    def __init__(self, value: object) -> None:
        self.value = value
        self.next: Node | None = None
```

## Binary search tree

En un BST, los valores menores están a la izquierda y los mayores a la
derecha según el contrato elegido. Buscar e insertar cuestan O(h), donde `h`
es la altura: O(log n) si está balanceado y O(n) en el peor caso. Un recorrido
in-order visita izquierda, luego el nodo, luego derecha; sobre un BST eso
produce los valores ya ordenados, sin llamar a `sorted`. Si un hijo no existe,
esa rama no hace trabajo. Un duplicado se ignora si el contrato lo pide.

## Qué debes poder explicar

- La invariante de cada estructura.
- El coste de cada operación pública.
- Por qué una estructura encaja mejor que otra para un problema.
- Diferencia entre coste promedio, amortizado y peor caso.
