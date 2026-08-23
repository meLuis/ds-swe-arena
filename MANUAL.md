# Manual de uso

Este repositorio está diseñado para que abras un ejercicio y programes. No
necesitas decidir dónde poner archivos ni buscar teoría dispersa.

## La estructura

```text
practice/
├── ROADMAP.md
├── 01_python_fundamentals/
│   ├── THEORY.md
│   └── 01_temperature_converter/
│       ├── TASK.md
│       ├── solution.py
│       ├── test_solution.py
│       └── NOTES.md
├── 02_oop/
├── 03_data_structures/
├── 04_complexity/
├── 05_algorithms/
├── 06_competitive_programming/
└── 07_final_project/
```

Cada bloque tiene un solo `THEORY.md`. Léelo al comenzar el bloque y vuelve a
consultarlo cuando lo necesites. Explica fundamentos y contiene como máximo
ejemplos pequeños que no resuelven los ejercicios.

Cada ejercicio contiene únicamente:

- `TASK.md`: contrato, restricciones y casos esperados.
- `solution.py`: el único archivo de código que modificas.
- `test_solution.py`: pruebas preparadas; no las cambies para obtener verde.
- `NOTES.md`: tu explicación después de programar.

Los archivos `__init__.py` solo permiten que pytest importe correctamente los
módulos. No necesitas abrirlos ni modificarlos.

## Flujo exacto para cada ejercicio

1. Lee el `THEORY.md` del bloque una vez.
2. Lee el `TASK.md` del ejercicio.
3. Antes de ver los asserts, intenta escribir dos ejemplos propios.
4. Implementa `solution.py`.
5. Ejecuta solo los tests de esa carpeta en modo visible: `uv run pytest -vv`.
6. Corrige hasta obtener verde y ejecuta Ruff.
7. Redacta `NOTES.md` con tus propias palabras.
8. Haz un commit y avanza al siguiente número.

Ejemplo de comandos:

```bash
uv run pytest practice/01_python_fundamentals/01_temperature_converter -vv
uv run ruff check .
uv run ruff format .
git add practice/01_python_fundamentals/01_temperature_converter
git commit -m "Solve temperature converter"
```

Durante el entrenamiento, reemplaza `-q` por `-vv`. Así verás una línea por
cada comportamiento probado, incluyendo `PASSED` o `FAILED`. Consulta
[`TESTING.md`](TESTING.md) para ver pruebas concretas por nombre, descubrir
todos los tests sin ejecutarlos y detenerte en el primer fallo.

Al ejecutar `uv run pytest` sobre todo el repositorio, los ejercicios aún no
resueltos fallarán con `NotImplementedError`. Eso es normal. Durante el mes,
ejecuta la carpeta del ejercicio actual.

## Cómo redactar `NOTES.md`

No copies teoría. Responde brevemente:

- ¿Qué enfoque usé y por qué?
- ¿Qué casos límite consideré?
- ¿Qué error cometí y cómo lo detecté?
- ¿Cuál es la complejidad temporal y espacial?
- ¿Podría explicarlo sin mirar el código?

## Regla para usar IA

Primero produce un intento. Después puedes pedirme una pista, revisión de un
fallo, casos límite o preguntas de entrevista. Si pides ayuda, especifica la
ruta del ejercicio. No pegues una solución generada sin poder reconstruirla.

## Ritmo del mes

Hay veinte ejercicios: uno por día laboral. Los fines de semana son para
repasar, recuperar retrasos y construir el proyecto final. El objetivo es
recuperar fluidez y criterio; no fingir que toda una carrera cabe en treinta
días.

Data Science será la segunda etapa. En esa etapa añadiremos dependencias,
datasets, notebooks y un proyecto analítico dentro de una estructura separada.

## Evaluación del maestro

No marcaré un ejercicio como terminado solo porque sus tests pasen. Revisaré
tres capas: corrección observable, calidad del razonamiento y calidad del
código. Te pediré que expliques decisiones, casos límite y complejidad.

Al terminar el roadmap, realiza el examen de
[`practice/08_final_exam/EXAM.md`](practice/08_final_exam/EXAM.md) sin IA ni
soluciones previas. La calificación del examen será también una medida de la
calidad de este entrenamiento: si el examen revela una laguna que el material
no preparó, corregiremos el material antes de avanzar.
