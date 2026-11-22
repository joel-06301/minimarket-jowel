# Registro de Pruebas y Aseguramiento de Calidad - Semana 7

**Proyecto:** Minimarket San José (`minimarket-jowel`)  
**Estudiante:** Joel Nicolás Rivera  
**Fecha:** 2026-11-22  

---

## 1. Reglas de Negocio y Tablas de Casos de Prueba

### Función 1: `obtener_alertas_bajo_stock(productos)`
* **Regla de negocio (Oráculo):** Retorna únicamente los productos cuyo `stock_actual` sea estrictamente menor (`<`) que su `umbral_minimo`. Si `stock_actual == umbral_minimo`, no genera alerta. Si `productos` no es lista, faltan claves, los valores no son numéricos (o son booleanos) o son `< 0`, lanza `TypeError`, `KeyError` o `ValueError`.
* **Ambigüedad detectada:** En Python, `isinstance(True, int)` evalúa como `True`. Se decidió explícitamente rechazar booleanos como valores de stock/umbral lanzando `TypeError`.

| ID | Técnica | Entrada (`stock`, `umbral`) | Resultado Esperado | Justificación |
| :--- | :--- | :--- | :--- | :--- |
| C-01 | Límite inferior | `(0, 1)` | En alerta (`True`) | Stock en cero requiere pedido |
| C-02 | Borde alerta | `(4, 5)` | En alerta (`True`) | Último valor de partición alerta (`umbral - 1`) |
| C-03 | Borde normal | `(5, 5)` | Sin alerta (`False`) | Primer valor de partición normal (`stock == umbral`) |
| C-04 | Partición normal | `(6, 5)` | Sin alerta (`False`) | Stock superior al umbral (`umbral + 1`) |
| C-05 | Límite cero | `(0, 0)` | Sin alerta (`False`) | `0 < 0` es falso |
| C-06 | Partición inválida | `stock = -1` / `stock = True` | `ValueError` / `TypeError` | Validación de integridad de entradas |

---

### Función 2: `calcular_precio_con_descuento(precio_unitario, cantidad, proximo_vencer, es_frecuente)`
* **Regla de negocio (Oráculo):**
  1. Si `proximo_vencer` es `True`: **30%** de descuento (no acumulable).
  2. Si `proximo_vencer` es `False`, `cantidad >= 10` **Y** `es_frecuente` es `True`: **15%** de descuento.
  3. Si `proximo_vencer` es `False` y solo se cumple `cantidad >= 10` **O** `es_frecuente` es `True`: **5%** de descuento.
  4. Ninguna condición: **0%** de descuento.
  5. `precio_unitario <= 0` o `cantidad < 1` lanzan `ValueError`.

#### Tabla de Decisión (3 condiciones -> 8 combinaciones)
| Regla | `proximo_vencer` | `cantidad >= 10` | `es_frecuente` | Descuento | Caso de Prueba (Entrada -> Esperado) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **R1** | V | V | V | **30%** | `(1000, 12, True, True)` -> `8400.0` |
| **R2** | V | V | F | **30%** | `(1000, 10, True, False)` -> `7000.0` |
| **R3** | V | F | V | **30%** | `(1000, 5, True, True)` -> `3500.0` |
| **R4** | V | F | F | **30%** | `(1000, 1, True, False)` -> `700.0` |
| **R5** | F | V | V | **15%** | `(2000, 10, False, True)` -> `17000.0` |
| **R6** | F | V | F | **5%** | `(2000, 10, False, False)` -> `19000.0` |
| **R7** | F | F | V | **5%** | `(2000, 9, False, True)` -> `17100.0` |
| **R8** | F | F | F | **0%** | `(2000, 9, False, False)` -> `19000.0` |

---

### Función 3: `validar_codigo_barras(codigo)`
* **Regla de negocio (Oráculo):** Retorna `True` únicamente si `codigo` es `str`, contiene solo dígitos numéricos, tiene longitud exacta de **8** (EAN-8) o **13** (EAN-13) caracteres, y no está compuesto exclusivamente por ceros (`"00000000"`). Si no es `str`, lanza `TypeError`.

| ID | Técnica | Entrada | Resultado Esperado | Justificación |
| :--- | :--- | :--- | :--- | :--- |
| B-01 | Límite EAN-8 | `"1234567"` (7 dígitos) | `False` | Un carácter por debajo del mínimo EAN-8 |
| B-02 | Límite EAN-8 | `"12345678"` (8 dígitos) | `True` | Longitud exacta EAN-8 |
| B-03 | Límite EAN-8 | `"123456789"` (9 dígitos) | `False` | Un carácter por encima de EAN-8 |
| B-04 | Límite EAN-13 | `"123456789012"` (12 dígitos) | `False` | Un carácter por debajo de EAN-13 |
| B-05 | Límite EAN-13 | `"7701234567890"` (13 dígitos) | `True` | Longitud exacta EAN-13 |
| B-06 | Límite EAN-13 | `"12345678901234"` (14 dígitos) | `False` | Un carácter por encima de EAN-13 |
| B-07 | Partición inválida | `"00000000"` / `"7701234A"` / `""` | `False` | Todos ceros, alfanumérico o vacío |
| B-08 | Tipo inválido | `7701234567890` (`int`) | `TypeError` | Entrada no es cadena de texto |

---

## 2. Revisión de las Pruebas Generadas por IA

| Prueba revisada | Decisión | Razón (Evaluación con las 3 preguntas) | Acción realizada |
| :--- | :--- | :--- | :--- |
| `test_descuento_acumulable` (propuesta inicial IA) | **Descartada** | La IA inventó una regla acumulando 30% + 15% = 45% cuando el producto vencía y era al por mayor. El esperado no salía de la regla del cliente. | Se eliminó y se fijó en la tabla de decisión que `proximo_vencer` aplica 30% exclusivo (R1-R4). |
| `test_alertas_stock_booleano` | **Corregida / Agregada** | La IA omitió probar `stock_actual = True`; en Python `True < 5` no lanzaba error. Era un hueco de validación real. | Se corrigió `inventario.py` para rechazar `bool` y se añadió el caso en `test_alertas_particiones_invalidas`. |
| `test_codigo_barras_longitud_10` | **Descartada** | Redundante frente a los valores límite de 9 y 12 dígitos que ya cubren la partición inválida intermedia. | Se descartó para evitar redundancia en `@pytest.mark.parametrize`. |

---

## 3. Evidencia de Mutaciones (Romper el Código a Propósito)

| # | Archivo y cambio introducido | Resultado al ejecutar `pytest -v` | Acción / Corrección |
| :--- | :--- | :--- | :--- |
| 1 | `inventario.py`: se cambió `if stock < umbral:` por `if stock <= umbral:` | **FALLÓ** (`test_alertas_valores_limite[5-5-False]` y `test_alertas_con_fixture_sintetico`). | Las pruebas atraparon el error en el borde exacto. Se restauró con `git restore inventario.py`. |
| 2 | `inventario.py`: se cambió `descuento = 0.15` por `descuento = 0.10` en `calcular_precio_con_descuento` | **FALLÓ** (`test_descuento_tabla_decision[2000.0-10-False-True-17000.0]`, obtuvo `18000.0 != 17000.0`). | La tabla de decisión detectó el porcentaje incorrecto. Se restauró con `git restore inventario.py`. |
| 3 | `inventario.py`: se comentó la validación `if set(codigo_limpio) == {"0"}:` | **FALLÓ** (`test_validar_codigo_barras_particiones[00000000-False]`). | La partición inválida de ceros detectó la omisión. Se restauró con `git restore inventario.py`. |

---

## 4. Datos de Prueba Sintéticos (`fixture`)

* **Origen:** Generados con IA bajo supervisión humana, ambientados en el contexto comercial de **Neiva, Huila (Minimarket San José)**, sin utilizar nombres, cédulas ni teléfonos de personas reales (teléfonos ficticios serie `300-000-010X`).
* **Ubicación:** Fixture `@pytest.fixture def catalogo_minimarket_neiva()` en `tests/test_inventario.py`.
* **Casos difíciles incluidos:**
  * **Caracteres especiales y tildes:** `"Panela Ñeja Huilense 500g"` (letra `ñ` y tilde).
  * **Apóstrofos y símbolos:** `"Café O'Higgins & Cía 250g"` (apóstrofo `'`, símbolo `&`, tilde).
  * **Texto vacío:** `""` en el campo `nombre` para verificar que el filtrado no dependa de cadenas no vacías.
  * **Valores en cero y bordes exactos:** `stock_actual: 0` y `stock_actual: 5` con `umbral_minimo: 5`.