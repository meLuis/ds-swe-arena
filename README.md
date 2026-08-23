# DS/SWE Arena

Repaso intensivo de ingeniería de software durante un mes. Existe una sola
ruta de trabajo: [`practice/`](practice/ROADMAP.md).

Antes de empezar, lee [`MANUAL.md`](MANUAL.md).

Para ver exactamente cada test aprobado, lee [`TESTING.md`](TESTING.md) y usa
`uv run pytest -vv`; `-q` oculta los nombres.

```bash
uv sync
uv run pytest practice/01_python_fundamentals/01_temperature_converter -q
uv run ruff check .
uv run ruff format .
```

Data Science no forma parte de esta primera etapa. Se añadirá cuando termine
este bloque, sin mezclar notebooks ni bibliotecas de datos con estos ejercicios.
