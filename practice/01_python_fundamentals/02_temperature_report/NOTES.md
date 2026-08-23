# Notes — Temperature report

## Enfoque
Decidí manejar los casos del problema con validaciones ifs y returns para cerrar rápido cuando se llegó a la respuesta o al caso esperado.
## Orden de validación
lanza un typeerror si los valores ingresados no son todos numeros, un valueerror si es que la unidad ingresada no es c o f también salta un value error si es que la lista de valores ingresada es vacía
## Errores y correcciones
Al principio interpreté que el resultado debía reportar únicamente valores en
Celsius para entradas en Celsius. Después entendí que el reporte debe expresar
siempre las estadísticas en Celsius, incluso cuando la entrada está en
Fahrenheit.

También decidí no reutilizar directamente las funciones del ejercicio
anterior porque este ejercicio requiere calcular mínimo, máximo, promedio y
cantidad, además de convertir los valores.

## Complejidad

- Tiempo: O(n) porque se usa un bucle for que recorre una lista de valores
- Espacio: O(n) porque en la conversión a float se crea una lista

## Lo puedo explicar sin mirar

Puedo explicar por qué se validan los tipos, cómo se convierte Fahrenheit a
Celsius, por qué la lista original no se modifica y por qué la complejidad
espacial y temporal son O(n).

El formato automático de Ruff no cambia la lógica; solo corrige espacios, saltos de línea, comas y estilo visual usando pep8.
