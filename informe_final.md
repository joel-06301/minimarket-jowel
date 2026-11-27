# Informe final del proyecto integrador

**Proyecto:** Sistema de Gestión de Inventario — Minimarket San José  
**Estudiante:** Joel Nicolás Rivera  
**Repositorio:** https://github.com/joel-06301/minimarket-jowel  
**Fecha:** 2026-11-26  

## 1. Resumen

En el Minimarket San José (Neiva, Huila), el control de stock mínimo, el cálculo de descuentos por proximidad de vencimiento o compra al por mayor y la verificación de códigos de barras se gestionaban manualmente, generando quiebres de inventario y errores de cobro. Para resolverlo, se desarrolló un sistema modular en Python 3.11 (`inventario.py`, interfaz de consola `main.py` e interfaz web local desacoplada en `web_app.py` + `static/` con persistencia en `catalogo.json`) aplicando inteligencia artificial generativa bajo supervisión humana en todas las fases del ciclo de vida: definición del problema, elicitación de requisitos, diseño de contratos y arquitectura, implementación bajo TDD, pruebas automatizadas con análisis estático y revisión de seguridad. Como resultado principal, se obtuvo una suite de **35 pruebas automatizadas** en verde (`100 %` de cobertura en la lógica de negocio), **0 errores** en el linter `ruff` y la detección temprana de tres fallos introducidos por la IA antes de llegar a producción.

## 2. Problema y usuario

El usuario directo del sistema es el administrador y cajero del **Minimarket San José**, un comercio minorista ubicado en Neiva, Huila, que maneja productos de rotación diaria y perecederos. Anteriormente, el control de inventario se llevaba mediante revisión visual de estanterías y anotaciones en cuaderno, mientras que los descuentos se calculaban mentalmente en caja, lo que ocasionaba olvidos en pedidos a proveedores, aplicación errónea de descuentos acumulados y fallos por códigos de barras mal digitados.

El comercio necesita una herramienta ligera, offline y confiable que alerte automáticamente cuando un producto cae por debajo de su umbral mínimo, calcule el precio final aplicando reglas de descuento no acumulables y valide la estructura estándar de códigos EAN-8 y EAN-13.

- **Evidencia de definición del problema (Módulo 1):** [README.md — Sección 1](https://github.com/joel-06301/minimarket-jowel/blob/main/README.md)
- **Evidencia de necesidades e historias de usuario (Módulo 2):** [registro_pruebas.md](https://github.com/joel-06301/minimarket-jowel/blob/main/registro_pruebas.md) y [bitacora_ia.md](https://github.com/joel-06301/minimarket-jowel/blob/main/bitacora_ia.md)

## 3. La IA en el ciclo de vida

| Módulo y fase | Qué hiciste con IA | Herramienta | Evidencia (enlace) | Cómo verificaste |
|---|---|---|---|---|
| 1. Fundamentos | Delimitar el problema operativo del Minimarket San José, definir el alcance del MVP y seleccionar el stack técnico (Python, `pytest`, `ruff`). | Gemini | [README.md](https://github.com/joel-06301/minimarket-jowel/blob/main/README.md) | Revisión contra las necesidades reales del comercio y descarte de dependencias pesadas (`pandas`). |
| 2. Requisitos | Estructurar el documento de requisitos con las historias de usuario (`HU-02`, `HU-06`, `HU-07`) con criterios de aceptación (éxito y error) y casos límite explícitos. | Gemini | [bitacora_ia.md](https://github.com/joel-06301/minimarket-jowel/blob/main/bitacora_ia.md) | Validación de reglas de negocio: descuentos no acumulables y exclusión de historias fuera del alcance del MVP. |
| 3. Diseño | Definir firmas de funciones con tipado estático, manejo explícito de excepciones (`TypeError`, `KeyError`, `ValueError`), persistencia JSON desacoplada y arquitectura web local (`web_app.py` + `static/`). | Gemini | [inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/inventario.py), [main.py](https://github.com/joel-06301/minimarket-jowel/blob/main/main.py) y [web_app.py](https://github.com/joel-06301/minimarket-jowel/blob/main/web_app.py) | Inspección de contratos funcionales y separación estricta entre lógica de negocio, interfaz de consola y frontend web (`static/`). |
| 4. Código | Implementar las tres funciones de inventario, la interfaz de consola, el servidor y panel web local de punto de venta, y corregir hallazgos de auditoría de tipos y seguridad. | Gemini y VS Code | [inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/inventario.py), [static/](https://github.com/joel-06301/minimarket-jowel/tree/main/static) y [revision_seguridad.md](https://github.com/joel-06301/minimarket-jowel/blob/main/revision_seguridad.md) | Análisis estático con `python -m ruff check .` (0 errores) y revisión manual línea por línea. |
| 5. Pruebas | Diseñar particiones de equivalencia, valores límite, tabla de decisión de 8 reglas, 35 pruebas parametrizadas y pruebas de mutación. | Gemini y `pytest` | [tests/test_inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/tests/test_inventario.py) y [registro_pruebas.md](https://github.com/joel-06301/minimarket-jowel/blob/main/registro_pruebas.md) | Ejecución con `python -m pytest -v` (35/35 en verde), medición de cobertura (`100 %`) y 3 mutantes atrapados. |
| 6. Operación | Documentar instalación, comandos de ejecución, flujo de CI/CD, persistencia local en `catalogo.json` y trazabilidad completa de uso de IA. | Gemini y Git | [README.md](https://github.com/joel-06301/minimarket-jowel/blob/main/README.md) y [catalogo.json](https://github.com/joel-06301/minimarket-jowel/blob/main/catalogo.json) | Pruebas funcionales en terminal (`python main.py`), servidor web local (`python web_app.py`), verificación de persistencia en disco y control de versiones en GitHub. |

## 4. Verificación: lo que la IA hizo mal y cómo lo encontraste

### Caso 1: Cálculo erróneo en la tabla de decisión de descuentos (Regla R8)

- **Fase:** Pruebas (diseño de oráculo de negocio para `HU-06`)
- **Qué propuso la IA:** Al generar la tabla de decisión para `calcular_precio_con_descuento`, la IA propuso un caso donde el producto no estaba próximo a vencer (`False`), tenía cantidad `5` (`< 10`, no es mayorista) y cliente frecuente `False`, asignando un precio esperado con `5 %` de descuento (`$9,500` sobre `$10,000`).
- **Qué estaba mal:** Violaba la regla de negocio definida en `HU-06`: cuando ninguna condición de descuento se cumple (`proximo_vencer=False`, `cantidad < 10`, `es_frecuente=False`), el descuento debe ser **`0 %`** (`$10,000`), no `5 %`.
- **Cómo lo detectaste:** Al revisar manualmente el oráculo matemático de cada fila de la tabla de decisión antes de ejecutar `pytest` contra la implementación.
- **Qué hiciste:** Se corrigió el valor esperado en la fila R8 de la tabla de decisión y en los parámetros de `@pytest.mark.parametrize` dentro de [tests/test_inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/tests/test_inventario.py) y [registro_pruebas.md](https://github.com/joel-06301/minimarket-jowel/blob/main/registro_pruebas.md).

### Caso 2: Aceptación silenciosa de valores booleanos como enteros (`True` / `False`)

- **Fase:** Código y seguridad (`HU-02` y `HU-06`)
- **Qué propuso la IA:** En la primera versión de validación de tipos, la IA utilizó únicamente `isinstance(stock_actual, int)` y `isinstance(cantidad, int)` para verificar los parámetros numéricos.
- **Qué estaba mal:** En Python, `bool` es una subclase de `int` (`isinstance(True, int)` evalúa a `True`), lo que permitía que un booleano pasara como `stock_actual = 1` o `cantidad = 1` sin lanzar excepción.
- **Cómo lo detectaste:** Mediante revisión crítica de seguridad enfocada en entradas maliciosas y pruebas de valores límite con tipos incompatibles.
- **Qué hiciste:** Se añadió la guarda explícita `isinstance(valor, bool)` antes de validar `int` o `float` en [inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/inventario.py), documentado en [revision_seguridad.md](https://github.com/joel-06301/minimarket-jowel/blob/main/revision_seguridad.md) y verificado en `test_descuento_entradas_invalidas`.

### Caso 3: Inclusión de funcionalidad fuera de alcance en la interfaz de consola

- **Fase:** Requisitos y diseño de interfaz (`main.py`)
- **Qué propuso la IA:** Al extender la interfaz interactiva con persistencia en `catalogo.json`, la IA incluyó una opción adicional en el menú para eliminar productos del catálogo (`opcion_eliminar_producto`).
- **Qué estaba mal:** La eliminación de productos no formaba parte de las historias de usuario aprobadas para el MVP (`HU-02`, `HU-06`, `HU-07`), introduciendo alcance no solicitado (*scope creep*) y riesgo de borrado accidental sin historia de respaldo.
- **Cómo lo detectaste:** Revisión de trazabilidad entre las opciones del menú de `main.py` y las historias de usuario definidas en el contrato funcional.
- **Qué hiciste:** Se rechazó la función de eliminación y se mantuvo `main.py` acotado estrictamente a consultar alertas de bajo stock (`HU-02`), calcular descuentos por vencimiento o volumen (`HU-06`) y validar códigos de barras (`HU-07`), registrando la decisión en [bitacora_ia.md](https://github.com/joel-06301/minimarket-jowel/blob/main/bitacora_ia.md).

## 5. Estado final del sistema

- **Arquitectura:** Arquitectura modular en Python 3.11 compuesta por el núcleo de reglas de negocio puras ([inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/inventario.py)), la interfaz interactiva en consola ([main.py](https://github.com/joel-06301/minimarket-jowel/blob/main/main.py)), el servidor HTTP local ([web_app.py](https://github.com/joel-06301/minimarket-jowel/blob/main/web_app.py)) con activos estáticos desacoplados ([static/index.html](https://github.com/joel-06301/minimarket-jowel/blob/main/static/index.html), [static/styles.css](https://github.com/joel-06301/minimarket-jowel/blob/main/static/styles.css), [static/app.js](https://github.com/joel-06301/minimarket-jowel/blob/main/static/app.js), [static/logo.png](https://github.com/joel-06301/minimarket-jowel/blob/main/static/logo.png)), persistencia local en JSON ([catalogo.json](https://github.com/joel-06301/minimarket-jowel/blob/main/catalogo.json)), configuración de análisis estático ([pyproject.toml](https://github.com/joel-06301/minimarket-jowel/blob/main/pyproject.toml)) y suite de pruebas desacoplada ([tests/test_inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/tests/test_inventario.py)).
- **Funcionalidades terminadas:**
  - **HU-02 — Alerta de bajo stock (`obtener_alertas_bajo_stock`):** Implementada y verificada. Filtra productos con `stock_actual < umbral_minimo` y valida estructura completa de diccionarios.
  - **HU-06 — Control de productos próximos a vencer (`calcular_precio_con_descuento`):** Implementada y verificada. Aplica descuentos jerárquicos no acumulables (`30 %` por proximidad de vencimiento, `15 %` por compra al por mayor y cliente frecuente, `5 %` por condición individual y `0 %` sin condición).
  - **HU-07 — Búsqueda rápida por código de barras (`validar_codigo_barras`):** Implementada y verificada. Valida el formato numérico estándar EAN-8 y EAN-13 rechazando cadenas compuestas únicamente por ceros.
  - **Menú interactivo con persistencia JSON (`main.py`):** Implementado y verificado localmente con almacenamiento permanente en `catalogo.json`.
  - **Interfaz web local de punto de venta (`web_app.py` y `static/`):** Implementada y verificada en navegador (`http://127.0.0.1:8000`) con panel de KPIs, filtrado de inventario en tiempo real, edición rápida de stock, calculadora de descuentos y verificador EAN-8/EAN-13 conectados a `catalogo.json`.
- **Pruebas:** **35 pruebas automatizadas** ejecutadas con `pytest` (`35 passed`), **100 % de cobertura** sobre `inventario.py`, **0 errores** en `ruff check .` y **3/3 mutantes detectados** en pruebas de mutación ([registro_pruebas.md](https://github.com/joel-06301/minimarket-jowel/blob/main/registro_pruebas.md)).
- **Pendientes:** Historias de gestión de cartera fiada (**HU-03** Registrar venta fiada a un cliente y **HU-04** Registrar abono a deuda de fiado) y sincronización multi-caja en red, las cuales quedaron fuera del alcance del MVP para priorizar las tres reglas críticas de inventario y punto de venta.

## 6. Reflexión ética y legal

| Principio | Decisión en mi proyecto | Evidencia |
|---|---|---|
| Datos personales (Ley 1581 de 2012) | No se recolectan ni procesan datos personales de clientes reales (nombres, cédulas, teléfonos ni correos). Todos los *fixtures* de prueba y el catálogo inicial usan datos sintéticos locales del comercio. | [tests/test_inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/tests/test_inventario.py) y [catalogo.json](https://github.com/joel-06301/minimarket-jowel/blob/main/catalogo.json) |
| Sesgo | Los descuentos se calculan únicamente bajo criterios objetivos y verificables (proximidad de vencimiento, cantidad $\ge 10$ o bandera booleana de cliente frecuente), sin variables demográficas ni discriminación. | [inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/inventario.py) |
| Transparencia | Se documentó explícitamente en el repositorio qué partes fueron asistidas por IA, qué sugerencias se modificaron y cuáles se rechazaron, incluyendo una sección dedicada en la documentación principal. | [README.md](https://github.com/joel-06301/minimarket-jowel/blob/main/README.md) y [bitacora_ia.md](https://github.com/joel-06301/minimarket-jowel/blob/main/bitacora_ia.md) |
| Responsabilidad | El estudiante asumió la validación de cada contrato, ejecutó localmente cada prueba antes de hacer *commit* y corrigió los errores lógicos generados por el modelo. | [registro_pruebas.md](https://github.com/joel-06301/minimarket-jowel/blob/main/registro_pruebas.md) |
| Propiedad intelectual y política de uso | Código original desarrollado bajo licencia MIT para uso académico, sin copiar fragmentos propietarios de terceros ni exponer secretos en el repositorio (`.gitignore` y `.env.example`). | [README.md](https://github.com/joel-06301/minimarket-jowel/blob/main/README.md) y [.gitignore](https://github.com/joel-06301/minimarket-jowel/blob/main/.gitignore) |

El dilema ético y técnico más relevante fue decidir cuánta autonomía otorgar a la IA al generar tanto el código de producción como las pruebas unitarias. Si la IA escribe simultáneamente la función y la prueba sin supervisión humana, existe el riesgo de validar un comportamiento incorrecto mediante pruebas sesgadas que confirman el mismo error (como ocurrió en la regla R8 de descuentos y en la validación de booleanos). Este dilema se resolvió estableciendo como norma no negociable la verificación independiente contra el oráculo de negocio antes de aceptar cualquier prueba, registrando cada hallazgo en la bitácora y aplicando pruebas de mutación para demostrar que la suite realmente detecta fallos.

## 7. Aprendizajes

Al finalizar este proyecto integrador aprendí a estructurar un desarrollo en Python con estándares profesionales: diseño orientado por contratos y tipado estático, pruebas parametrizadas con `pytest`, análisis estático con `ruff`, pruebas de mutación para evaluar la calidad real de los tests y trazabilidad completa mediante bitácoras de IA.

Al principio confié demasiado en que las tablas de decisión y los casos límite generados por la IA eran matemáticamente exactos por el solo hecho de verse bien redactados y pasar en verde. Comprendí que una prueba en verde no garantiza calidad si el valor esperado está mal calculado. En un próximo proyecto, definiría primero los casos límite y los oráculos de negocio en papel antes de pedirle código a la IA, y configuraría desde el primer *commit* un flujo automatizado de integración continua (GitHub Actions) que ejecute `ruff` y `pytest` en cada `push`.

## 8. Anexos

- **Bitácora completa de uso de IA:** [bitacora_ia.md](https://github.com/joel-06301/minimarket-jowel/blob/main/bitacora_ia.md)
- **Registro de pruebas, tabla de decisión y mutaciones:** [registro_pruebas.md](https://github.com/joel-06301/minimarket-jowel/blob/main/registro_pruebas.md)
- **Informe de auditoría de código y seguridad:** [revision_seguridad.md](https://github.com/joel-06301/minimarket-jowel/blob/main/revision_seguridad.md)
- **Código fuente y suite de pruebas:** [inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/inventario.py), [main.py](https://github.com/joel-06301/minimarket-jowel/blob/main/main.py), [web_app.py](https://github.com/joel-06301/minimarket-jowel/blob/main/web_app.py), [static/](https://github.com/joel-06301/minimarket-jowel/tree/main/static), [tests/test_inventario.py](https://github.com/joel-06301/minimarket-jowel/blob/main/tests/test_inventario.py)
