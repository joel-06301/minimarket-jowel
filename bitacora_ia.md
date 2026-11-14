# Bitácora de uso de IA

Proyecto: Minimarket San José
Estudiante: Joel Nicolás Rivera
Funcionalidad: HU-02 Alerta de bajo stock (Incremento revisado y seguridad)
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

### Entrada 6 (Semana 6 - Revisión con IA)

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** Solicitar segunda revisión de seguridad y calidad sobre `inventario.py` y `test_inventario.py` evaluando inyección, secretos, validación y reglas de linter `ruff`.
- **Decisión:** Aceptada con cambios
- **Por qué:** La IA detectó correctamente la falta de validación de claves/tipos y ausencia de docstring, pero marcó como posible fuga de información el `ValueError` del contrato (falso positivo descartado).
- **Verificación:** Ejecución de `python -m ruff check .` sin errores y verificación manual línea por línea documentada en `revision_seguridad.md`.
- **Commit relacionado:** Refactor y seguridad: validación de tipos, claves y docstring en inventario.py

### Entrada 7 (Semana 6 - Corrección de seguridad)

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** Incorporar validaciones explícitas (`KeyError` y `TypeError`) en `obtener_alertas_bajo_stock`, agregar el docstring completo y crear 2 pruebas nuevas de robustez.
- **Decisión:** Aceptada
- **Por qué:** Protege la función ante diccionarios incompletos o datos no numéricos sin alterar las 5 pruebas originales de la Semana 5.
- **Verificación:** Ejecución de `python -m pytest` pasando 7 de 7 pruebas en verde y `ruff check .` en 0 errores tras ajustar longitud de línea (`E501`).
- **Commit relacionado:** Seguridad: configuración de ruff, entorno y pruebas de validación

### Entrada 8 (Semana 6 - Documentación y README)

- **Fecha:** 2026-11-14
- **Prompt o sugerencia:** Estructurar el informe `revision_seguridad.md` y actualizar el `README.md` con las 8 secciones obligatorias del proyecto.
- **Decisión:** Aceptada con cambios
- **Por qué:** Se ajustaron los bloques de comandos de instalación y ejecución para comprobar que funcionaran exactamente en el repositorio local.
- **Verificación:** Revisión completa contra los 7 criterios de la rúbrica de evaluación de la Semana 6.
- **Commit relacionado:** Documentación Semana 6: informe de seguridad, README y bitácora actualizada

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 4 |
| Aceptadas con cambios | 3 |
| Rechazadas | 1 |

## Errores que atraparon las pruebas

Durante la fase en rojo (Semana 5), la prueba `test_stock_negativo_lanza_excepcion` falló inicialmente porque la función solo retornaba `pass` (retorno implícito de `None`), lo que causó un `TypeError: object of type 'NoneType' has no len()` en las demás pruebas y falló en lanzar la excepción esperada. En la Semana 6, el linter `ruff` detectó una línea de 90 caracteres (`E501`) en la validación de claves, la cual fue dividida para respetar el estándar de 88 caracteres.

## Reflexión final (5 a 8 líneas)

El asistente de IA fue una herramienta fundamental tanto para estructurar los casos de prueba iniciales como para realizar una segunda auditoría de seguridad sobre el código ya funcional. Contrastar los hallazgos de la IA permitió distinguir vulnerabilidades reales (falta de validación de tipos y claves en diccionarios) de falsos positivos (uso de `assert` en pytest o `ValueError` controlado). Asimismo, combinar pruebas automatizadas con el análisis estático de `ruff` garantizó que las correcciones de seguridad no rompieran el comportamiento previo. En futuras iteraciones, implementaré validaciones de esquema y configuración de linter desde el inicio del repositorio.