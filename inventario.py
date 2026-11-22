def obtener_alertas_bajo_stock(productos: list[dict]) -> list[dict]:
    """Filtra los productos cuyo stock actual está por debajo del umbral mínimo.

    Args:
        productos (list[dict]): Lista de productos con 'nombre', 'stock_actual'
            y 'umbral_minimo'.

    Returns:
        list[dict]: Productos con stock_actual < umbral_minimo.

    Raises:
        TypeError: Si 'productos' no es lista o valores no son numéricos.
        KeyError: Si faltan 'stock_actual' o 'umbral_minimo'.
        ValueError: Si 'stock_actual' o 'umbral_minimo' son negativos.
    """
    if not isinstance(productos, list):
        raise TypeError("El parámetro 'productos' debe ser una lista.")

    alertas: list[dict] = []
    for producto in productos:
        if "stock_actual" not in producto or "umbral_minimo" not in producto:
            raise KeyError(
                "Cada producto debe incluir 'stock_actual' y 'umbral_minimo'."
            )

        stock = producto["stock_actual"]
        umbral = producto["umbral_minimo"]

        if (
            isinstance(stock, bool)
            or isinstance(umbral, bool)
            or not isinstance(stock, (int, float))
            or not isinstance(umbral, (int, float))
        ):
            raise TypeError("El stock y el umbral deben ser valores numéricos.")

        if stock < 0 or umbral < 0:
            raise ValueError("El stock y el umbral deben ser números no negativos.")

        if stock < umbral:
            alertas.append(producto)

    return alertas


def calcular_precio_con_descuento(
    precio_unitario: float,
    cantidad: int,
    proximo_vencer: bool,
    es_frecuente: bool,
) -> float:
    """Calcula el total a pagar aplicando reglas de descuento del minimarket.

    Args:
        precio_unitario (float): Precio base por unidad (> 0).
        cantidad (int): Unidades compradas (>= 1).
        proximo_vencer (bool): True si el producto vence en menos de 48 horas.
        es_frecuente (bool): True si el cliente está registrado como frecuente.

    Returns:
        float: Valor total redondeado a 2 decimales tras aplicar el descuento.

    Raises:
        ValueError: Si precio_unitario <= 0 o cantidad < 1.
        TypeError: Si los parámetros no tienen los tipos esperados.
    """
    if (
        isinstance(precio_unitario, bool)
        or not isinstance(precio_unitario, (int, float))
        or isinstance(cantidad, bool)
        or not isinstance(cantidad, int)
    ):
        raise TypeError("Precio debe ser numérico y cantidad debe ser entero.")

    if not isinstance(proximo_vencer, bool) or not isinstance(es_frecuente, bool):
        raise TypeError("Las banderas de condición deben ser booleanas.")

    if precio_unitario <= 0 or cantidad < 1:
        raise ValueError("El precio debe ser mayor a 0 y la cantidad al menos 1.")

    subtotal = precio_unitario * cantidad

    if proximo_vencer:
        descuento = 0.30
    elif cantidad >= 10 and es_frecuente:
        descuento = 0.15
    elif cantidad >= 10 or es_frecuente:
        descuento = 0.05
    else:
        descuento = 0.0

    return round(subtotal * (1 - descuento), 2)


def validar_codigo_barras(codigo: str) -> bool:
    """Valida el formato estándar EAN-8 o EAN-13 de un producto del minimarket.

    Args:
        codigo (str): Cadena con el código de barras a verificar.

    Returns:
        bool: True si es válido (8 o 13 dígitos numéricos y no todos ceros).

    Raises:
        TypeError: Si el código recibido no es una cadena (str).
    """
    if not isinstance(codigo, str):
        raise TypeError("El código de barras debe ser una cadena de texto.")

    codigo_limpio = codigo.strip()
    if len(codigo_limpio) not in (8, 13) or not codigo_limpio.isdigit():
        return False

    if set(codigo_limpio) == {"0"}:
        return False

    return True