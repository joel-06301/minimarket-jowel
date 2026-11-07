# Minimarket San José

## Funcionalidad de la semana 5: Alerta de bajo stock (HU-02)

### Historia de Usuario
**HU-02**: Como Administrador, quiero ver un listado de productos con stock por debajo del límite mínimo para realizar los pedidos a proveedores a tiempo.

### Criterios de Aceptación
- **Éxito**: Si el stock actual es menor al umbral mínimo, el producto debe incluirse en la lista de reabastecimiento.
- **Sin Alertas**: Si todos los productos superan su umbral mínimo, la lista de retorno estará vacía.

---

### Contrato de la Función

- **Nombre de la función:** `obtener_alertas_bajo_stock(productos)`
- **Firma / Tipos:** `list[dict] -> list[dict]`
- **Parámetros de entrada:** 
  - `productos`: Lista de diccionarios con `nombre`, `stock_actual` y `umbral_minimo`.
- **Salida:** Lista de diccionarios conteniendo únicamente los productos en alerta.
- **Supuestos y Casos Límite:**
  - Si `stock_actual` es igual al `umbral_minimo`, NO entra en alerta.
  - Lista vacía retorna lista vacía.
  - Valores negativos en stock lanzan `ValueError`.

#### Ejemplos:
1. Normal: `[{"nombre": "Azúcar", "stock_actual": 8, "umbral_minimo": 10}]` -> `[{"nombre": "Azúcar", "stock_actual": 8, "umbral_minimo": 10}]`
2. Sin Alertas: `[{"nombre": "Leche", "stock_actual": 12, "umbral_minimo": 5}]` -> `[]`
3. Límite: `[{"nombre": "Sal", "stock_actual": 5, "umbral_minimo": 5}]` -> `[]`

### Cómo ejecutar las pruebas
```bash
pytest

