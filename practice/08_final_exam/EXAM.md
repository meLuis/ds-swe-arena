# Examen final — Python y fundamentos de SWE

**Tiempo recomendado:** 3 horas 30 minutos  
**Puntaje:** 120 puntos en las preguntas. La rúbrica de abajo repondera la
entrega a 100 para interpretar el resultado.  
**Material permitido:** documentación oficial de Python y pytest. No se permite
IA, copiar soluciones previas ni consultar tus `solution.py` durante la sesión.

Este examen debe resolverse en un commit separado. Si una pregunta no puede
completarse, entrega el razonamiento, la complejidad y el punto exacto donde te
bloqueaste. Una solución incompleta pero bien explicada recibe crédito parcial.

## Parte A — Python fundamentals (15 puntos)

### 1. Transformación de registros (8 puntos)

Implementa una función que reciba una lista de diccionarios con las claves
`name` y `score`, y retorne una **nueva** lista con nombres normalizados y
score como `float`, conservando únicamente scores entre 0 y 100 inclusive. No
mutes la lista de entrada ni los diccionarios originales. Define qué ocurre
con registros inválidos y justifícalo.

Incluye al menos cuatro tests propios, uno de ellos comprobando que la entrada
queda intacta.

### 2. Explicación (7 puntos)

Explica con un ejemplo pequeño **distinto** de los katas la diferencia entre
mutar una lista recibida y crear una lista nueva. Incluye cuándo elegirías
cada comportamiento. Un test verde en un ejercicio previo no sustituye esta
explicación.

## Parte B — OOP (15 puntos)

### 3. Diseño de un préstamo (15 puntos)

Diseña e implementa una clase `LoanBook` que pueda registrar libros,
prestarlos y devolverlos. Debe proteger sus invariantes, rechazar transiciones
inválidas y exponer solo operaciones de dominio. Escribe tests y explica qué
responsabilidad no pertenece a la clase.

## Parte C — Data structures (20 puntos)

### 4. Cola con prioridad simple (12 puntos)

Implementa una estructura que permita `add(value, priority)` y `remove()`.
Siempre debe retirar primero la menor prioridad; ante empate, respeta el orden
de inserción. No uses una librería de cola con prioridad. Escribe tests para
vacío, empate y varios niveles.

### 5. Invariantes (8 puntos)

Explica las invariantes de tu estructura y la complejidad temporal y espacial
de cada operación pública. Compara tu diseño con una cola FIFO.

## Parte D — Complexity (15 puntos)

### 6. Análisis comparativo (15 puntos)

Para cada operación, escribe complejidad temporal y espacial en mejor y peor
caso cuando corresponda, justificando la respuesta:

- búsqueda en un diccionario;
- búsqueda binaria iterativa;
- recorrido BFS de un grafo;
- selección de un mínimo mediante dos ciclos anidados;
- inserción en un BST degenerado.

Después, elige una operación que optimizarías y explica el intercambio entre
memoria y tiempo.

## Parte E — Algorithms (20 puntos)

### 7. Intervalos sin solapamiento (12 puntos)

Dada una lista de intervalos `(start, end)`, retorna la cantidad mínima de
intervalos que debes eliminar para que los restantes no se solapen. Define el
tratamiento de intervalos que solo comparten un extremo. Implementa tests de
casos normales, vacíos, anidados y empatados. Justifica tu estrategia.

### 8. Camino y explicación (8 puntos)

Explica por qué BFS encuentra el camino mínimo en un grafo no ponderado y por
qué esa afirmación no se puede trasladar sin cambios a aristas con pesos.

## Parte F — Competitive programming (15 puntos)

### 9. Procesamiento de eventos (15 puntos)

Recibe eventos con formato `(timestamp, user, action)` ya ordenados por tiempo.
Retorna el primer usuario que complete la secuencia `open → edit → submit`
sin que aparezca `cancel` entre sus eventos. Si ninguno lo logra, retorna
`None`. Define comportamiento para usuarios repetidos y escribe tests.

## Parte G — Integración (20 puntos)

### 10. Revisión de código (10 puntos)

Escribe una función deliberadamente imperfecta que procese datos y luego haz
una revisión de ella. Identifica al menos cinco problemas entre corrección,
complejidad, mutación, nombres, validación y tests. Corrígela y demuestra el
cambio con pruebas.

### 11. Comunicación técnica (10 puntos)

Redacta una nota breve para otro ingeniero explicando una decisión importante
de tu examen. Debe incluir contrato, supuestos, complejidad, casos límite y
qué cambiarías si la entrada creciera cien veces.

## Rúbrica

| Criterio | Peso |
|---|---:|
| Corrección y casos límite | 30 |
| Tests propios y calidad de evidencia | 20 |
| Complejidad y elección de estructuras | 20 |
| Diseño, claridad y mantenibilidad | 15 |
| Explicación técnica | 15 |
| **Total** | **100** |

Interpretación:

- 90–100: listo para avanzar a una etapa aplicada con autonomía.
- 75–89: fundamentos funcionales; requiere reforzar algunos temas.
- 60–74: progreso real, pero todavía depende de guía frecuente.
- menos de 60: repetiremos los bloques débiles antes de añadir Data Science.
