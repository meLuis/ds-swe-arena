# Proyecto final — Study Tracker CLI

Construye un rastreador de estudio pequeño y terminado.

## Dominio obligatorio

Implementa `StudyTracker` en `solution.py`:

- `complete(route, minutes)` registra una ruta no vacía y minutos positivos.
- `completed_routes()` retorna rutas en orden de registro.
- `total_minutes()` suma el tiempo.
- `save(path)` persiste JSON.
- `load(path)` reconstruye un tracker guardado.

## Interfaz que debes crear

Después de pasar tests, crea `cli.py` con comandos para agregar, listar, mostrar
total, guardar y cargar. No se exige framework externo.

## Fuera de alcance

Interfaz gráfica, usuarios, base de datos, autenticación y API web. El objetivo
es terminar y probar una aplicación pequeña.
