import pytest

from inventario import (
    calcular_precio_con_descuento,
    obtener_alertas_bajo_stock,
    validar_codigo_barras,
)


# --- FIXTURE CON DATOS SINTÉTICOS LOCALES Y CASOS DIFÍCILES (PASO 6) ---
@pytest.fixture
def catalogo_minimarket_neiva() -> list[dict]:
    """Provee productos sintéticos del contexto local con caracteres especiales."""
    return [
        {
            "nombre": "Panela Ñeja Huilense 500g",
            "stock_actual": 0,  # Caso límite en cero
            "umbral_minimo": 5,
            "codigo": "7701234567890",
            "telefono_proveedor": "300-000-0101",
        },
        {
            "nombre": "Café O'Higgins & Cía 250g",  # Apóstrofo y tilde
            "stock_actual": 5,  # Borde exacto (no entra en alerta)
            "umbral_minimo": 5,
            "codigo": "77098765",
            "telefono_proveedor": "300-000-0102",
        },
        {
            "nombre": "",  # Texto vacío en nombre
            "stock_actual": 4,  # Justo debajo del umbral (4 < 5)
            "umbral_minimo": 5,
            "codigo": "1234567890123",
            "telefono_proveedor": "300-000-0103",
        },
        {
            "nombre": "Achiras del Magdalena",
            "stock_actual": 20,  # Partición válida sin alerta
            "umbral_minimo": 10,
            "codigo": "7705554443332",
            "telefono_proveedor": "300-000-0104",
        },
    ]


# --- 1. PRUEBAS DE OBTENER_ALERTAS_BAJO_STOCK (PARTICIONES Y LÍMITES) ---
def test_alertas_con_fixture_sintetico(catalogo_minimarket_neiva):
    resultado = obtener_alertas_bajo_stock(catalogo_minimarket_neiva)
    assert len(resultado) == 2
    assert resultado[0]["nombre"] == "Panela Ñeja Huilense 500g"
    assert resultado[1]["nombre"] == ""


@pytest.mark.parametrize(
    ("stock", "umbral", "espera_alerta"),
    [
        (0, 1, True),  # Límite inferior: stock en cero
        (4, 5, True),  # Borde superior de partición alerta: stock = umbral - 1
        (5, 5, False),  # Borde inferior de partición normal: stock == umbral
        (6, 5, False),  # Partición normal: stock = umbral + 1
        (0, 0, False),  # Límite ambos en cero: 0 no es menor que 0
    ],
)
def test_alertas_valores_limite(stock, umbral, espera_alerta):
    productos = [{"nombre": "Producto Prueba", "stock_actual": stock, "umbral_minimo": umbral}]
    resultado = obtener_alertas_bajo_stock(productos)
    assert (len(resultado) == 1) is espera_alerta


@pytest.mark.parametrize(
    ("entrada", "error_esperado"),
    [
        ("no_es_lista", TypeError),  # Partición inválida: tipo no lista
        ([{"nombre": "Sal"}], KeyError),  # Partición inválida: faltan claves
        ([{"nombre": "Sal", "stock_actual": "5", "umbral_minimo": 10}], TypeError),  # String
        ([{"nombre": "Sal", "stock_actual": True, "umbral_minimo": 10}], TypeError),  # Booleano
        ([{"nombre": "Sal", "stock_actual": -1, "umbral_minimo": 5}], ValueError),  # Stock < 0
        ([{"nombre": "Sal", "stock_actual": 5, "umbral_minimo": -1}], ValueError),  # Umbral < 0
    ],
)
def test_alertas_particiones_invalidas(entrada, error_esperado):
    with pytest.raises(error_esperado):
        obtener_alertas_bajo_stock(entrada)


# --- 2. PRUEBAS DE CALCULAR_PRECIO_CON_DESCUENTO (TABLA DE DECISIÓN Y LÍMITES) ---
@pytest.mark.parametrize(
    ("precio", "cantidad", "proximo_vencer", "es_frecuente", "total_esperado"),
    [
        (1000.0, 12, True, True, 8400.0),  # R1: Próximo a vencer + mayor + frecuente -> 30%
        (1000.0, 10, True, False, 7000.0),  # R2: Próximo a vencer + mayor (borde 10) -> 30%
        (1000.0, 5, True, True, 3500.0),  # R3: Próximo a vencer + frecuente -> 30%
        (1000.0, 1, True, False, 700.0),  # R4: Solo próximo a vencer (borde cant 1) -> 30%
        (2000.0, 10, False, True, 17000.0),  # R5: Mayor (borde 10) Y frecuente -> 15%
        (2000.0, 10, False, False, 19000.0),  # R6: Solo mayor (borde 10) -> 5%
        (2000.0, 9, False, True, 17100.0),  # R7: Solo frecuente (borde cant 9 < 10) -> 5%
        (2000.0, 9, False, False, 19000.0),  # R8: Ninguna condición (borde cant 9) -> 0%
    ],
)
def test_descuento_tabla_decision(
    precio, cantidad, proximo_vencer, es_frecuente, total_esperado
):
    total = calcular_precio_con_descuento(precio, cantidad, proximo_vencer, es_frecuente)
    assert total == pytest.approx(total_esperado)


@pytest.mark.parametrize(
    ("precio", "cantidad", "proximo_vencer", "es_frecuente", "error_esperado"),
    [
        (0.0, 5, False, False, ValueError),  # Límite inválido: precio en cero
        (-100.0, 5, False, False, ValueError),  # Partición inválida: precio negativo
        (1000.0, 0, False, False, ValueError),  # Límite inválido: cantidad en cero
        ("1000", 5, False, False, TypeError),  # Partición inválida: precio string
        (1000.0, 5, "si", False, TypeError),  # Partición inválida: flag no booleano
    ],
)
def test_descuento_entradas_invalidas(
    precio, cantidad, proximo_vencer, es_frecuente, error_esperado
):
    with pytest.raises(error_esperado):
        calcular_precio_con_descuento(precio, cantidad, proximo_vencer, es_frecuente)


# --- 3. PRUEBAS DE VALIDAR_CODIGO_BARRAS (PARTICIONES Y LÍMITES) ---
@pytest.mark.parametrize(
    ("codigo", "esperado"),
    [
        ("1234567", False),  # Borde inválido: 7 dígitos (EAN-8 - 1)
        ("12345678", True),  # Borde válido: 8 dígitos exactos (EAN-8)
        ("123456789", False),  # Borde inválido: 9 dígitos (EAN-8 + 1)
        ("123456789012", False),  # Borde inválido: 12 dígitos (EAN-13 - 1)
        ("7701234567890", True),  # Borde válido: 13 dígitos exactos (EAN-13)
        ("12345678901234", False),  # Borde inválido: 14 dígitos (EAN-13 + 1)
        ("00000000", False),  # Partición inválida: todos ceros EAN-8
        ("7701234A", False),  # Partición inválida: contiene letra
        ("", False),  # Partición inválida: cadena vacía
    ],
)
def test_validar_codigo_barras_particiones(codigo, esperado):
    assert validar_codigo_barras(codigo) is esperado


def test_validar_codigo_barras_tipo_invalido():
    with pytest.raises(TypeError):
        validar_codigo_barras(7701234567890)