# Teoría — Proyecto final

El proyecto integra funciones, OOP, persistencia y pruebas. Separa el dominio
de la interfaz: la clase administra reglas y estado; el CLI traduce comandos de
usuario a llamadas del dominio. JSON es un formato de persistencia, no el
modelo interno del objeto.

Diseña primero el flujo feliz y luego validaciones. Mantén las operaciones de
archivo en métodos explícitos para poder probarlas con rutas temporales. Una
prueba debe observar comportamiento público, no depender de atributos internos.
