# DS/SWE Arena

Repaso intensivo de fundamentos de ingeniería de software con Python durante
un mes. El objetivo es recuperar capacidad de resolver problemas, escribir
tests, analizar complejidad y explicar decisiones técnicas.

Este repositorio no es todavía un proyecto de Data Science. Esa etapa vendrá
después de aprobar el examen final.

Antes de empezar, lee [`MANUAL.md`](MANUAL.md).

## Ruta actual

Todo el trabajo está dentro de [`practice/`](practice/ROADMAP.md):

- `01_python_fundamentals/`: funciones, tipos, colecciones y validación.
- `02_oop/`: estado, invariantes y responsabilidades de objetos.
- `03_data_structures/`: pila, cola, lista enlazada y BST.
- `04_complexity/`: análisis de tiempo y espacio.
- `05_algorithms/`: búsqueda, ordenamiento, merge y BFS.
- `06_competitive_programming/`: patrones de resolución bajo tiempo.
- `07_final_project/`: Study Tracker CLI.
- `08_final_exam/`: evaluación final de 100 puntos.

Cada ejercicio tiene cuatro archivos de trabajo:

```text
TASK.md          contrato del ejercicio
solution.py      único archivo que implementas
test_solution.py tests preparados
NOTES.md         explicación que redactas tú
```

La teoría de cada bloque está en su propio `THEORY.md`.

## Estado

El ejercicio `01_python_fundamentals/01_temperature_converter` está aprobado.
El siguiente ejercicio es `01_python_fundamentals/02_temperature_report`.
Consulta el estado completo en [`practice/ROADMAP.md`](practice/ROADMAP.md).

## Configuración y comandos

```bash
uv sync
uv run pytest practice/01_python_fundamentals/02_temperature_report
uv run ruff check .
uv run ruff format .
```

Pytest está configurado para mostrar cada test individualmente. Evita `-q`
durante el entrenamiento porque oculta los nombres de los casos.

Para entender todas las opciones de testing, consulta [`TESTING.md`](TESTING.md).

## Criterio de avance

No se marca un ejercicio como terminado solo porque sus tests pasen. Debes
tener tests verdes, Ruff limpio, `NOTES.md` razonado y capacidad de explicar
tu solución. Después de cada revisión, actualiza el roadmap, haz commit y
push.

El examen final se realiza sin IA ni soluciones previas. Su resultado también
sirve para evaluar si este entrenamiento preparó correctamente los temas.
