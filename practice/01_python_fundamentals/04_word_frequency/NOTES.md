# Notes — Word frequency

## Enfoque

Validé que la entrada fuera texto y posteriormente creé un diccionario que creaba una key de una palabra nueva recibida al splitear el texto original, buscaba la key existente en el diccionario y el valor aumentaba en 1, si no estaba presente se iniciaba en 1.

## Elección de estructura

Pienso que cada palabra debía registrar su conteo, la estructura diccionario era muy conveniente, al trabajar con claves y valores asimismo permite una búsqueda eficiente con comandos built in

## Errores y correcciones

Lo hice sin la función get originalmente, pero bajo la misma lógica, también resultó al final opté por get.

## Complejidad

- Tiempo: O(n) Se recorre mediante un bucle for cada palabra del texto
- Espacio: O(n) Se crea una estructura tipo diccionario guarda hasta n cosas, además en el split ya se crea una lista de palabras proporcional al texto.



## Lo puedo explicar sin mirar



TypeError, isinstance(dato_de_entrada,tipo_a_comparar), get(), orden lower() y luego split() no viceversa