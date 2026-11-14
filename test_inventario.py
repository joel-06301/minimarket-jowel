import pytest
from inventario import obtener_alertas_bajo_stock

# --- CASOS NORMALES ---
def test_detecta_producto_bajo_stock():
    productos = [
        {"nombre": "Azúcar 1kg", "stock_actual": 8, "umbral_minimo": 10},
        {"nombre": "Arroz 1kg", "stock_actual": 20, "umbral_minimo": 10}
    ]
    resultado = obtener_alertas_bajo_stock(productos)
    assert len(resultado) == 1
    assert resultado[0]["nombre"] == "Azúcar 1kg"

def test_todos_productos_sin_alertas():
    productos = [
        {"nombre": "Leche 1L", "stock_actual": 15, "umbral_minimo": 5},
        {"nombre": "Café 250g", "stock_actual": 10, "umbral_minimo": 2}
    ]
    resultado = obtener_alertas_bajo_stock(productos)
    assert resultado == []

# --- CASOS LÍMITE ---
def test_lista_productos_vacia():
    resultado = obtener_alertas_bajo_stock([])
    assert resultado == []

def test_stock_igual_al_umbral_no_genera_alerta():
    productos = [{"nombre": "Sal 500g", "stock_actual": 5, "umbral_minimo": 5}]
    resultado = obtener_alertas_bajo_stock(productos)
    assert resultado == []

# --- CASO DE ERROR ---
def test_stock_negativo_lanza_excepcion():
    productos = [{"nombre": "Aceite", "stock_actual": -2, "umbral_minimo": 5}]
    with pytest.raises(ValueError):
        obtener_alertas_bajo_stock(productos)

# --- PRUEBAS DE ROBUSTEZ / ABUSO (SEMANA 6) ---
def test_producto_sin_claves_requeridas_lanza_key_error():
    productos = [{"nombre": "Panela"}]
    with pytest.raises(KeyError):
        obtener_alertas_bajo_stock(productos)


def test_stock_no_numerico_lanza_type_error():
    productos = [{"nombre": "Harina", "stock_actual": "cinco", "umbral_minimo": 10}]
    with pytest.raises(TypeError):
        obtener_alertas_bajo_stock(productos)