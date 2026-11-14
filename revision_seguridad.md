# Informe de Revisión de Código y Seguridad - Semana 6

**Proyecto:** Minimarket San José  
**Módulo evaluado:** `inventario.py` (HU-02: Alerta de bajo stock)  
**Estudiante:** Joel Nicolás Rivera
**Fecha:** 2026-11-14  

---

## 1. Herramientas y Criterios Usados

* **Linter y análisis estático:** `ruff` (v0.7.4) configurado en `pyproject.toml` con las reglas `E` (estilo PEP8), `F` (errores lógicos Pyflakes), `B` (bugs probables flake8-bugbear) y `S` (seguridad flake8-bandit).
* **Pruebas automatizadas:** `pytest` (v7.1.2).
* **Lista de verificación de seguridad aplicada:**
  1. **Inyección:** *No aplica.* El incremento actual procesa estructuras en memoria (`list[dict]`) y no ejecuta consultas SQL ni comandos de sistema.
  2. **Secretos:** *Revisado.* Se verificó el código fuente y el historial de Git (`git log -p`) confirmando ausencia de contraseñas, tokens o llaves API. Se creó `.gitignore` y `.env.example`.
  3. **Contraseñas:** *No aplica.* La HU-02 corresponde al módulo de inventario y no gestiona autenticación ni almacenamiento de credenciales.
  4. **Control de acceso:** *No aplica en esta fase.* Aún no se ha implementado capa de sesión/roles; se mitigó la integridad de datos validando estrictamente esquemas y tipos de entrada.
  5. **Dependencias:** *Revisado.* Solo se utilizan librerías estándar de Python en producción (`inventario.py`), y las herramientas de desarrollo (`pytest`, `ruff`) tienen versión fijada en `requirements.txt`.

---

## 2. Tabla de Hallazgos

| ID | Archivo | Línea | Problema detectado | Categoría | Severidad | Corrección aplicada | Commit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| H-01 | `inventario.py` | 1 | Ausencia de *docstring* formal explicando parámetros, retorno y excepciones. | Documentación / Mantenibilidad | Baja | Se redactó *docstring* estilo Google con tipos y excepciones. | `Refactor y seguridad: validación de tipos...` |
| H-02 | `inventario.py` | 3 | Acceso directo a claves (`p["stock_actual"]`) sin validar existencia ni tipo numérico, exponiendo fallos no controlados ante entradas corruptas. | Validación de entradas / Seguridad | Media | Se añadieron validaciones explícitas (`isinstance`, verificación de claves) lanzando `TypeError` y `KeyError`. | `Refactor y seguridad: validación de tipos...` |
| H-03 | `test_inventario.py` | 38-46 | Falta de pruebas unitarias para entradas malformadas o abuso de tipos. | Pruebas de seguridad | Media | Se agregaron 2 pruebas nuevas (`KeyError` y `TypeError`), alcanzando 7/7 pruebas en verde. | `Seguridad: configuración de ruff...` |

---

## 3. Segunda Revisión con IA (Verificación)

Se solicitó al asistente de IA auditar el código de la Semana 5 bajo reglas de seguridad y calidad:

* **Hallazgos Reales (confirmados):**
  * Falta de validación de esquema y tipos en los diccionarios recibidos por `obtener_alertas_bajo_stock` (corregido en H-02).
  * Falta de *docstring* detallado en la función principal (corregido en H-01).
* **Falsos Positivos (descartados):**
  * La IA advirtió sobre el uso de `raise ValueError` como posible fuga de información; se descartó porque el mensaje es genérico, no revela rutas ni datos sensibles y forma parte del contrato funcional de la HU-02.
  * La regla `S101` de `ruff` marcó el uso de `assert` en `test_inventario.py`; es un falso positivo esperado en suites de `pytest`, por lo que se excluyó únicamente para archivos de test en `pyproject.toml`.
* **Aspecto importante que la IA no detectó:**
  * La IA no advirtió que el repositorio carecía de un archivo `.gitignore` y `.env.example`, lo que provocaba que carpetas temporales (`__pycache__/`) quedaran rastreadas en los commits de la semana anterior.

---

## 4. Pendientes y Mejoras Futuras

1. **Control de acceso por roles:** Cuando se integre la interfaz o API en próximas iteraciones, restringir la consulta y modificación de umbrales mínimos únicamente al rol *Administrador*.
2. **Persistencia segura:** Al conectar una base de datos (SQLite/PostgreSQL), implementar consultas parametrizadas para prevenir inyección SQL.
3. **Auditoría automatizada en CI:** Integrar `ruff check` y `pip-audit` en un flujo de GitHub Actions.