# Minimarket San José - Sistema de Gestión de Inventario

## 1. Qué es

Sistema modular en Python para el control de inventario y punto de venta del **Minimarket San José** (Neiva, Huila). Implementa tres reglas de negocio principales:
- **HU-02 (Alerta de bajo stock):** Identifica automáticamente los productos cuyo inventario actual (`stock_actual`) se encuentra por debajo del umbral mínimo (`umbral_minimo`) para gestionar pedidos a proveedores a tiempo.
- **HU-06 (Control de productos próximos a vencer y descuentos):** Calcula el valor total de venta aplicando descuentos jerárquicos no acumulables por proximidad de vencimiento (`30 %`), compra al por mayor y cliente frecuente (`15 %`), o condición individual (`5 %`).
- **HU-07 (Búsqueda rápida y validación de códigos de barras):** Verifica el formato estándar numérico **EAN-8** y **EAN-13** de los productos registrados.

## 2. Requisitos

- Python 3.11 o superior.
- `pytest` (v7.1.2) para ejecución de pruebas unitarias y parametrizadas.
- `ruff` (v0.7.4) para análisis estático y revisión de seguridad.

## 3. Instalación

Clona el repositorio e instala las dependencias en tu entorno local:

```bash
git clone https://github.com/joel-06301/minimarket-jowel.git
cd minimarket-jowel
pip install -r requirements.txt
```

## 4. Ejecución

### Interfaz web local (Punto de Venta)
Inicia el servidor local desacoplado y abre `[http://127.0.0.1:8000](http://127.0.0.1:8000)` en tu navegador:

```bash
python web_app.py
```

### Interfaz interactiva en consola
Ejecuta el menú en terminal con persistencia automática en `catalogo.json`:

```bash
python main.py
```

### Prueba directa de funciones del núcleo (`inventario.py`)
El módulo `inventario.py` expone tres funciones validadas con manejo explícito de excepciones (`TypeError`, `KeyError`, `ValueError`):

- `obtener_alertas_bajo_stock(productos: list[dict]) -> list[dict]`
- `calcular_precio_con_descuento(precio_unitario: float, cantidad: int, proximo_vencer: bool, es_frecuente: bool) -> float`
- `validar_codigo_barras(codigo: str) -> bool`

```bash
python -c "from inventario import obtener_alertas_bajo_stock, calcular_precio_con_descuento, validar_codigo_barras; print(obtener_alertas_bajo_stock([{'nombre': 'Azúcar 1kg', 'stock_actual': 4, 'umbral_minimo': 10}])); print(calcular_precio_con_descuento(2000.0, 10, False, True)); print(validar_codigo_barras('7701234567890'))"
```

## 5. Pruebas

Ejecuta la suite de pruebas automatizadas (**35 pruebas** con particiones de equivalencia, valores límite, tabla de decisión y datos sintéticos) y el linter `ruff` con:

```bash
python -m pytest -v
python -m ruff check .
```

El diseño de los casos de prueba, la tabla de decisión, la revisión crítica de la IA y las evidencias de mutaciones se encuentran detallados en `registro_pruebas.md`.

## 6. Estructura del Proyecto

```text
minimarket-jowel/
├── static/
│   ├── app.js               # Lógica reactiva del punto de venta web
│   ├── index.html           # Estructura de la interfaz web
│   ├── logo.png             # Identidad visual de Minimarket San José
│   └── styles.css           # Estilos de la interfaz web
├── tests/
│   ├── __init__.py          # Paquete de pruebas automatizadas
│   └── test_inventario.py   # 35 pruebas parametrizadas y fixtures con datos sintéticos
├── .env.example             # Plantilla de variables de entorno
├── .gitignore               # Exclusión de archivos temporales y secretos
├── bitacora_ia.md           # Registro cronológico del uso responsable de IA
├── catalogo.json            # Persistencia local del catálogo de productos
├── informe_final.md         # Informe final del proyecto integrador (Markdown)
├── informe_final.pdf        # Informe final del proyecto integrador (PDF)
├── inventario.py            # Lógica de negocio: bajo stock, descuentos y códigos de barras
├── main.py                  # Interfaz interactiva en consola
├── presentacion.html        # Presentación ejecutiva del proyecto
├── pyproject.toml           # Configuración de reglas de estilo y seguridad (ruff)
├── README.md                # Documentación general del proyecto
├── registro_pruebas.md      # Diseño de casos, tabla de decisión y mutaciones
├── requirements.txt         # Dependencias con versiones fijadas
├── revision_seguridad.md    # Informe de auditoría de código y seguridad
└── web_app.py               # Servidor HTTP local y API REST en Python
```

## 7. Uso de IA

El desarrollo y revisión de este proyecto contó con la asistencia de **Gemini** bajo supervisión humana, metodología TDD y diseño formal de pruebas:

- Generación inicial de casos de prueba y contrato funcional.
- Segunda revisión de seguridad, identificación de falsos positivos y mejora en validación de tipos.
- Diseño de tablas de decisión, pruebas parametrizadas con `@pytest.mark.parametrize` y datos sintéticos locales verificados contra el oráculo de negocio.
- Todo el historial de decisiones aceptadas, ajustadas y rechazadas se encuentra documentado en `bitacora_ia.md`.

## 8. Autor y Licencia

- **Autor:** Joel Nicolás Rivera — Fundación Escuela Tecnológica de Neiva (FET).
- **Licencia:** Uso académico bajo licencia MIT.

