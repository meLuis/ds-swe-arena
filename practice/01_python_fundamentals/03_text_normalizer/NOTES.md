# Notes — Text normalizer

## Enfoque
Usé una condicional para validar el input recibido como texto y retornar la union con " " de la lista de palabras obtenidas al quitar n cantidad de espacios y poner las iniciales de las palabras en mayus.
## Casos límite
Si el input usa algo diferente a solo espacios tendría que modificarse el split y una validación por cada elemento de la lista para que solo los true pasen.
## Errores y correcciones
Intenté hacerlo sin split solo con strips y luego quitando la palabra de turno hasta que encuentre otro espacio y luego igualar el texto a la cadena restante e iterar, creo que es una aproximación válida pero al final decidí usar el split me pareció bastante conveniente porque también se hacía cargo de las tabulaciones y saltos de línea
## Complejidad

- Tiempo: O(n) diría que se recorre toda la cadena
- Espacio: O(n) más que seguro que se crea una lista y nuevas subcadenas

## Lo puedo explicar sin mirar
Esta vez todo