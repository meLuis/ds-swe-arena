# Teoría — Python fundamentals

## Valores, variables y tipos

Python asocia nombres con objetos. Los tipos básicos de esta etapa son `int`,
`float`, `str`, `bool` y `None`. Una anotación como `value: float` comunica el
contrato esperado, pero Python no la valida automáticamente durante la
ejecución.

Los números soportan `+`, `-`, `*`, `/`, `//`, `%` y `**`. `/` siempre produce
un `float`. Las comparaciones producen booleanos y pueden combinarse con
`and`, `or` y `not`.

## Condicionales y validación

`if`, `elif` y `else` seleccionan una ruta. Valida primero las precondiciones
que hacen inseguro el resto del cálculo. Usa `TypeError` cuando el tipo de dato
es incorrecto y `ValueError` cuando el tipo es aceptable pero su valor no.

Ejemplo no relacionado con los ejercicios:

```python
def ticket_price(age: int) -> float:
    if age < 0:
        raise ValueError("age cannot be negative")
    return 5.0 if age < 12 else 10.0
```

## Colecciones

- `list`: secuencia mutable y ordenada.
- `tuple`: secuencia inmutable.
- `dict`: asociación de claves únicas con valores. `'clave' in mapping`
  comprueba existencia; acceder a una clave ausente lanza `KeyError`.
- `set`: valores únicos con búsquedas promedio O(1).

Itera directamente sobre valores cuando no necesitas índices. Usa
`enumerate` cuando sí los necesitas. Los métodos que modifican una colección
pueden alterar datos que pertenecen al llamador; crea una copia cuando el
contrato exige preservar la entrada.

Mutar una entrada significa cambiar el objeto que te pasaron. Devolver un
valor nuevo deja intacto lo que pertenecía al llamador. Ejemplo ajeno a los
ejercicios:

```python
def mark_done_inplace(flags: list[bool]) -> None:
    flags[0] = True  # muta la lista original


def marked_done(flags: list[bool]) -> list[bool]:
    return [True, *flags[1:]]  # lista nueva; `flags` no cambia
```

`flags[0] = True`, `append`, `sort` o `clear` mutan. `flags = flags + [True]`
o una comprensión reasignan un nombre local: el llamador sigue viendo la lista
antigua. Elige mutar cuando el contrato es actualizar estado compartido (una
cola, un tablero). Elige copiar cuando el llamador debe poder reutilizar la
entrada.

## Strings

Los strings son inmutables. Métodos como `strip`, `lower`, `title` y `split`
devuelven nuevos valores. `" ".join(parts)` combina una secuencia de strings.

## Funciones

Una función debe tener entradas, salida y errores claros. Prefiere retornos a
efectos secundarios. Los parámetros mutables no deben usarse como valores por
defecto. Una función pequeña y determinista es fácil de probar.

## Qué debes poder explicar

- Diferencia entre mutar una entrada y devolver un valor nuevo.
- Cuándo elegir lista, diccionario o conjunto.
- Diferencia entre `TypeError` y `ValueError`.
- Qué comunica una anotación de tipo y qué no garantiza.
