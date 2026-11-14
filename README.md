# Minimarket San José - Sistema de Gestión de Inventario

## 1. Qué es
Sistema modular en Python para el control de inventario del **Minimarket San José**. Implementa la Historia de Usuario **HU-02 (Alerta de bajo stock)**, permitiendo identificar automáticamente los productos cuyo inventario actual (`stock_actual`) se encuentra por debajo del umbral mínimo (`umbral_minimo`) para gestionar pedidos a proveedores a tiempo.

## 2. Requisitos
* Python 3.11 o superior.
* `pytest` (v7.1.2) para ejecución de pruebas unitarias.
* `ruff` (v0.7.4) para análisis estático y revisión de seguridad.

## 3. Instalación
Clona el repositorio e instala las dependencias en tu entorno local:

```bash
git clone [https://github.com/joel-06301/minimarket-jowel.git](https://github.com/joel-06301/minimarket-jowel.git)
cd minimarket-jowel
pip install -r requirements.txt
```

## 4. Ejecución
La función principal `obtener_alertas_bajo_stock(productos: list[dict]) -> list[dict]` recibe una lista de diccionarios con las claves `nombre`, `stock_actual` y `umbral_minimo`, y retorna únicamente los productos en alerta (lanzando `ValueError` si hay valores negativos, `KeyError` si faltan claves y `TypeError` si los tipos son inválidos).

Puedes probarla directamente desde la terminal:

```bash
python -c "from inventario import obtener_alertas_bajo_stock; print(obtener_alertas_bajo_stock([{'nombre': 'Azúcar', 'stock_actual': 8, 'umbral_minimo': 10}]))"
```

## 5. Pruebas
Ejecuta la suite de pruebas automatizadas (7 pruebas unitarias y de validación de seguridad) y el linter con:

```bash
python -m pytest
python -m ruff check .
```

## 6. Estructura del Proyecto
```text
minimarket-jowel/
├── .env.example           # Plantilla de variables de entorno
├── .gitignore             # Exclusión de archivos temporales y secretos
├── pyproject.toml         # Configuración de reglas de estilo y seguridad (ruff)
├── requirements.txt       # Dependencias con versiones fijadas
├── inventario.py          # Lógica principal de alertas de bajo stock (HU-02)
├── test_inventario.py     # Pruebas unitarias y de robustez con pytest
├── revision_seguridad.md  # Informe de auditoría de código y seguridad (Semana 6)
├── bitacora_ia.md         # Registro cronológico del uso responsable de IA
└── README.md              # Documentación general del proyecto
```

## 7. Uso de IA
El desarrollo y revisión de este proyecto contó con la asistencia de **Gemini** bajo supervisión humana y metodología TDD:
* Generación inicial de casos de prueba y contrato funcional.
* Segunda revisión de seguridad, identificación de falsos positivos y mejora en validación de tipos.
* Redacción asistida de *docstrings* y documentación técnica verificada contra el código fuente.
* Todo el historial de decisiones aceptadas, ajustadas y rechazadas se encuentra documentado en `bitacora_ia.md`.

## 8. Autor y Licencia
* **Autor:** Joel Nicolás Rivera — Fundación Escuela Tecnológica de Neiva (FET).
* **Licencia:** Uso académico bajo licencia MIT.

