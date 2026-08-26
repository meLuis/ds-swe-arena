# Notes — Student records

## Enfoque
Validar que se tienen los nombres y notas de cada estudiante asimismo que las notas sean números y luego comparar la nota obtenida con la nota mínima para agregarlo a la lista de aprobados.
## Validaciones
Primero si no está el nombre o la nota del estudiante salta un ValueError indicando la falta de claves. Si la nota obtenida no es un número salta un TypeError señalandolo.
## Errores y correcciones
No se acepta poner "name" or "grade" not in student, porque cada desde el primer string devolvería true, ponerlos entre paréntesis tampoco ayuda devolverá true y ya no valida el segundo key ("grade"). Se corrigió con doble comparación en el if conectados por el OR.
## Complejidad

- Tiempo: O(n) se recorre los n elementos de la lista ingresada
- Espacio: O(n) se devuelve la lista de aprobados que puede contener hasta los n alumnos

## Lo puedo explicar sin mirar
Las reglas en las condicionales son iguales a los conjuntos en matemáticas discretas, llamar usando el método get evita los errores aunque se puede forzar el ValueError con un get si obtengo None y forzar el TypeError si obtengo nota no numérica o incluso un negativo.