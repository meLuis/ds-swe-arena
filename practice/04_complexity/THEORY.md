# Teoría — Complejidad algorítmica

Big O describe cómo crecen tiempo o memoria respecto al tamaño de entrada. No
mide segundos exactos. Ignora constantes y términos dominados al analizar el
crecimiento.

## Órdenes frecuentes

- O(1): trabajo independiente del tamaño.
- O(log n): el problema se reduce por un factor en cada paso.
- O(n): se procesa la entrada una vez.
- O(n log n): frecuente en ordenamientos eficientes.
- O(n²): pares o ciclos anidados sobre la misma entrada.

Ejemplo: recorrer una lista para construir un conjunto realiza O(n) trabajo y
usa O(n) espacio auxiliar. Dos recorridos consecutivos siguen siendo O(n), no
O(2n). Dos recorridos anidados suelen ser O(n²).

## Tiempo versus espacio

Cuenta también colecciones auxiliares, recursión y copias. El resultado que el
contrato exige devolver normalmente se distingue del espacio auxiliar, pero
debes declarar qué convención estás usando.

Las operaciones de un diccionario o conjunto son O(1) en promedio, no una
garantía absoluta. Una solución puede intercambiar memoria adicional por menos
tiempo. Si un segundo recorrido anidado te deja en O(n²), pregunta si un
diccionario o un conjunto puede recordar lo ya visto y bajar el tiempo a O(n)
promedio.

## Método de análisis

1. Define `n`.
2. Identifica las operaciones que dependen de `n`.
3. Conserva el término dominante.
4. Analiza mejor/promedio/peor caso cuando difieran.
5. Declara el espacio auxiliar por separado.
