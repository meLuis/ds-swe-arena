# Notes — Bank account

## Estado e invariante

Estado: balance(mutable), owner(fijo)

Invariante: Los montos ya sea retiro o depósito no pueden ser negativos, no puede haber sobregiro

## Responsabilidad de la clase

Actualizar el estado del balance del owner,  validar que no se interactúe con un valor negativo (e incluyendo al 0) o que el balance lo sea.

## Errores y correcciones

El orden en

```python
self._balance += amount
```

sí importa y no es lo mismo que

```python
self._balance = +amount
```

donde reemplaza el valor de la variable balance por el de la variable monto (respetando el signo a la izquierda +-)

## Complejidad de métodos

Solo son operaciones aritméticas simples con el input recibido, el espacio y tiempo debe ser O(1)

## Lo puedo explicar sin mirar

Uso de @property, invariante y estado (mutable o fijo)
