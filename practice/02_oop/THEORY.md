# Teoría — Programación orientada a objetos

## Objetos y responsabilidades

Una clase agrupa estado y operaciones que protegen sus invariantes. No crees
una clase solo para agrupar funciones: úsala cuando existe una entidad con
estado que cambia en el tiempo.

`__init__` establece un objeto válido. Los métodos reciben `self` y operan
sobre ese estado. Un atributo con prefijo `_` comunica que es interno. Una
propiedad de solo lectura permite consultar estado sin exponer cómo se guarda.
`ValueError` rechaza un valor de dominio inválido; `KeyError` rechaza un
identificador o clave que no existe. `sorted(items)` devuelve una lista nueva
ordenada y no muta la colección original.

Ejemplo no relacionado con los ejercicios:

```python
class Counter:
    def __init__(self) -> None:
        self._value = 0

    @property
    def value(self) -> int:
        return self._value

    def increment(self) -> None:
        self._value += 1
```

## Invariantes

Una invariante es una condición que siempre debe ser cierta para un objeto
válido. Valida antes de cambiar el estado, de modo que una operación fallida
no deje el objeto a medias.

## Encapsulación y diseño

- Una clase debe tener una responsabilidad cohesionada.
- Evita getters y setters sin propósito; expón operaciones del dominio.
- No permitas que un método devuelva una colección interna mutable si el
  llamador podría romper el estado.
- Prefiere composición: objetos que colaboran, en lugar de jerarquías de
  herencia profundas.

## Qué debes poder explicar

- Qué estado pertenece al objeto y qué invariante protege.
- Por qué una operación es método en vez de función.
- Qué ocurre con el estado cuando una validación falla.
- Diferencia entre una propiedad y un atributo público mutable.
