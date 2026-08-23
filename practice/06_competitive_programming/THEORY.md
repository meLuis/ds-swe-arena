# Teoría — Resolución competitiva

Competitive programming entrena traducción rápida de un enunciado a un modelo,
selección de estructura y control de casos límite. La velocidad viene de un
proceso repetible, no de escribir código sin plan.

## Proceso

1. Identifica entrada, salida y restricciones.
2. Resuelve manualmente dos ejemplos, incluido uno pequeño.
3. Estima la complejidad máxima aceptable.
4. Elige patrón y estructura.
5. Implementa y prueba límites antes de optimizar.

## Patrones de este bloque

Una pila permite validar delimitadores anidados: una apertura queda pendiente
hasta encontrar su cierre correspondiente. Para ordenar con dos criterios,
Python compara tuplas de izquierda a derecha; invertir un criterio numérico
puede expresarse usando su negativo.

Ejemplo ajeno a los ejercicios:

```python
people = [("Mia", 30), ("Ana", 20)]
people.sort(key=lambda person: (person[1], person[0]))
```

## Bajo tiempo

Si pasan 10 minutos sin una idea, vuelve a restricciones y ejemplos. Si una
solución bruta cabe en los límites, impleméntala primero. Después de resolver,
repite el problema desde cero con cronómetro y sin mirar tu código.
