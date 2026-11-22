# Bitácora de uso de IA

Proyecto: Minimarket San José
Estudiante: Joel Nicolás Rivera
Funcionalidad: HU-02 Alerta de bajo stock, HU-03 Descuentos y HU-04 Código de barras (Suite de pruebas Semana 7)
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

### Entrada 9 (Semana 7 - Diseño de casos y tablas de decisión)

- **Fecha:** 2026-11-22
- **Prompt o sugerencia:** Diseñar tablas de casos de prueba con particiones de equivalencia, valores límite y tabla de decisión para las 3 funciones de `inventario.py`.
- **Decisión:** Aceptada con cambios
- **Por qué:** La IA estructuró correctamente los bordes EAN-8/EAN-13 y las 8 combinaciones de descuento, pero inicialmente asumió que los descuentos eran acumulables y calculó mal el esperado de la fila R8 (`19000.0` en lugar de `18000.0`).
- **Verificación:** Se contrastó cada fila contra el oráculo de negocio en `registro_pruebas.md` antes de aprobar las pruebas.
- **Commit relacionado:** Semana 7: suite parametrizada en tests/, registro_pruebas.md y bitácora

### Entrada 10 (Semana 7 - Generación y revisión de suite pytest)

- **Fecha:** 2026-11-22
- **Prompt o sugerencia:** Generar suite de pruebas parametrizadas con `@pytest.mark.parametrize`, `pytest.approx` y `pytest.raises` en `tests/test_inventario.py`.
- **Decisión:** Aceptada con cambios
- **Por qué:** Se descartó una prueba redundante de longitud 10 en códigos de barras, se corrigió el esperado de R8 a `18000.0` y se añadió el caso límite con valores booleanos (`True`/`False`) en `stock_actual`.
- **Verificación:** Ejecución de `python -m pytest -v` pasando las 35 pruebas en verde y verificación de 3 mutaciones intencionales en `inventario.py`.
- **Commit relacionado:** Semana 7: suite parametrizada en tests/, registro_pruebas.md y bitácora

### Entrada 11 (Semana 7 - Datos sintéticos y fixture)

- **Fecha:** 2026-11-22
- **Prompt o sugerencia:** Generar datos sintéticos locales para el fixture `catalogo_minimarket_neiva` sin datos de personas reales.
- **Decisión:** Aceptada
- **Por qué:** Permitió probar caracteres especiales (`ñ`, tildes, apóstrofo `'`), cadenas vacías y stock en cero con productos típicos del Huila y teléfonos ficticios.
- **Verificación:** Revisión manual de privacidad y ejecución limpia con `python -m ruff check .` y `python -m pytest -v`.
- **Commit relacionado:** Semana 7: suite parametrizada en tests/, registro_pruebas.md y bitácora

## Resumen

| Decisión | Cantidad |
|---|---|
| Aceptadas | 5 |
| Aceptadas con cambios | 5 |
| Rechazadas | 1 |

## Errores que atraparon las pruebas

Durante la fase en rojo (Semana 5), la prueba `test_stock_negativo_lanza_excepcion` falló inicialmente porque la función solo retornaba `pass` (retorno implícito de `None`). En la Semana 6, `ruff` detectó una línea de 90 caracteres (`E501`). En la Semana 7, ejecutar la suite reveló que el valor esperado de la fila R8 en la tabla de decisión tenía un error manual (`19000.0` en lugar de `18000.0` para `2000.0 * 9` sin descuento), y las 3 mutaciones introducidas en `inventario.py` (`<=` en bordes, porcentaje `0.10` en lugar de `0.15`, y omisión de ceros en códigos de barras) fueron atrapadas inmediatamente por las pruebas.

## Reflexión final (5 a 8 líneas)

El asistente de IA agilizó la creación de tablas de decisión, pruebas parametrizadas con `@pytest.mark.parametrize` y datos sintéticos locales en un `fixture`. Sin embargo, revisar cada prueba contra el oráculo de negocio permitió detectar y corregir un error en el valor esperado de la fila R8 (`18000.0`) y descartar reglas inventadas sobre descuentos acumulables. Asimismo, introducir mutaciones deliberadas en `inventario.py` demostró que la suite es capaz de atrapar fallos reales en los bordes y condiciones combinadas. En futuros desarrollos, seguiré definiendo primero la regla de negocio y los valores límite antes de generar el código de pruebas con IA.