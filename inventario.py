def obtener_alertas_bajo_stock(productos: list[dict]) -> list[dict]:
    """Filtra los productos cuyo stock actual está por debajo del umbral mínimo.

    Args:
        productos (list[dict]): Lista de diccionarios de productos. Cada diccionario
            debe contener las claves 'nombre' (str), 'stock_actual' (int | float)
            y 'umbral_minimo' (int | float).

    Returns:
        list[dict]: Lista de diccionarios con los productos que requieren
            reabastecimiento (stock_actual < umbral_minimo).

    Raises:
        TypeError: Si 'productos' no es una lista o los valores numéricos son inválidos.
        KeyError: Si algún producto no contiene 'stock_actual' o 'umbral_minimo'.
        ValueError: Si 'stock_actual' o 'umbral_minimo' son menores que cero.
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

        if not isinstance(stock, (int, float)) or not isinstance(umbral, (int, float)):
            raise TypeError("El stock y el umbral deben ser valores numéricos.")

        if stock < 0 or umbral < 0:
            raise ValueError("El stock y el umbral deben ser números no negativos.")

        if stock < umbral:
            alertas.append(producto)

    return alertas