# Bitácora de uso de IA

Proyecto: Minimarket San José
Estudiante: Joel
Funcionalidad: HU-02 Alerta de bajo stock
Asistente usado: Gemini (Chat)

## Entradas

### Entrada 1

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Definir el contrato de la función obtener_alertas_bajo_stock en el README.md con especificación de casos límite.
- **Decisión:** Aceptada
- **Por qué:** Permitió establecer claramente la firma de la función, tipos de datos y los 3 ejemplos requeridos por la rúbrica.
- **Verificación:** Se validó que el README.md incluyera supuestos como lista vacía y valores negativos.
- **Commit relacionado:** 1092348 - Pruebas de productos por pedir (en rojo)

### Entrada 2

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Generar un conjunto inicial de 5 pruebas unitarias con pytest (casos normales, límites y de error).
- **Decisión:** Aceptada con cambios
- **Por qué:** Las pruebas propuestas eran buenas, pero se ajustaron las estructuras de los diccionarios para alinearlos a los nombres de claves exactos (`stock_actual` y `umbral_minimo`).
- **Verificación:** Ejecución de `python -m pytest` que resultó en 5 pruebas fallidas (`FFFFF`), confirmando el ciclo TDD en rojo.
- **Commit relacionado:** 1092348 - Pruebas de productos por pedir (en rojo)

### Entrada 3

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Sugerir una biblioteca externa (pandas) para filtrar la lista de diccionarios del inventario.
- **Decisión:** Rechazada
- **Por qué:** Agregaba dependencias innecesarias para una función sencilla de filtrado; se prefirió usar la librería estándar de Python.
- **Verificación:** Se decidió implementar un bucle for tradicional y posteriormente list comprehension.
- **Commit relacionado:** 6f4dcca - Implementación de alertas de bajo stock (en verde)

### Entrada 4

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Implementación de la función usando bucle tradicional e instrucción raise ValueError para stock o umbral negativo.
- **Decisión:** Aceptada
- **Por qué:** Cumplía con la lógica de negocio requerida y manejaba correctamente las excepciones exigidas en los criterios de aceptación.
- **Verificación:** Ejecución de `python -m pytest` pasando satisfactoriamente (5 passed).
- **Commit relacionado:** 6f4dcca - Implementación de alertas de bajo stock (en verde)

### Entrada 5

- **Fecha:** 2026-11-07
- **Prompt o sugerencia:** Refactorizar el filtrado de productos utilizando list comprehension y any().
- **Decisión:** Aceptada
- **Por qué:** Simplificó el código reduciendo líneas sin alterar el comportamiento ni romper las pruebas existentes.
- **Verificación:** Re-ejecución de `python -m pytest` manteniendo el estado verde (5 passed).
- **Commit relacionado:** Refactor: simplificación con list comprehension y validación de stock

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 3 |
| Aceptadas con cambios | 1 |
| Rechazadas | 1 |

## Errores que atraparon las pruebas

Durante la fase en rojo, la prueba `test_stock_negativo_lanza_excepcion` falló inicialmente porque la función solo retornaba `pass` (retorno implícito de `None`), lo que causó un `TypeError: object of type 'NoneType' has no len()` en las demás pruebas y falló en lanzar la excepción esperada. Esto confirmó que las pruebas eran capaces de detectar cuando la lógica de validación de entradas no estaba implementada.

## Reflexión final (5 a 8 líneas)

El asistente de IA fue una herramienta fundamental para agilizar la estructuración de la documentación y los casos de prueba iniciales de la HU-02. Las pruebas automatizadas permitieron atrapar inconsistencias de retorno y asegurar que la validación de valores negativos funcionara correctamente antes de dar por terminada la función. La refactorización final demostró cómo la IA ayuda a escribir código más limpio y legible sin arriesgar la estabilidad del software. En futuras funcionalidades, definiré desde el primer momento las estructuras de datos fijas antes de solicitar la generación de pruebas para evitar ajustes manuales en los nombres de las claves.