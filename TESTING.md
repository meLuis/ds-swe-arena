# Cómo leer tus tests

No uses `-q` durante el entrenamiento: significa *quiet* y convierte los
resultados en puntos. Usa modo muy detallado:

```bash
uv run pytest -vv
```

Desde la carpeta de un ejercicio:

```bash
uv run pytest -vv
```

Desde cualquier ubicación:

```bash
uv run --project /home/luis/Escritorio/ds-swe-arena pytest /home/luis/Escritorio/ds-swe-arena/practice/01_python_fundamentals/01_temperature_converter -vv
```

Verás una línea por cada caso:

```text
test_solution.py::test_celsius_to_fahrenheit_reference_values PASSED
test_solution.py::test_fahrenheit_to_celsius_reference_values PASSED
```

Si una parte falla, aparecerá como `FAILED` con el nombre exacto del caso y
el valor esperado/obtenido. Corrige una causa a la vez y vuelve a ejecutar.

## Comandos útiles

Ver qué pruebas existen sin ejecutarlas:

```bash
uv run pytest --collect-only -vv
```

Mostrar solo fallos y un resumen de marcas:

```bash
uv run pytest -vv -ra
```

Detenerse en el primer fallo:

```bash
uv run pytest -vv -x
```

Ejecutar una prueba concreta por su nombre:

```bash
uv run pytest -vv -k "fahrenheit"
```

La documentación de qué debe cumplir cada ejercicio está en su `TASK.md`.
Los nombres de las pruebas indican los comportamientos concretos que se
verifican. No necesitas abrir `test_solution.py` para trabajar, aunque puedes
consultarlo después de intentar resolver el contrato.
