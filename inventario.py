def obtener_alertas_bajo_stock(productos: list[dict]) -> list[dict]:
    if any(p["stock_actual"] < 0 or p["umbral_minimo"] < 0 for p in productos):
        raise ValueError("El stock y el umbral deben ser números no negativos.")

    return [p for p in productos if p["stock_actual"] < p["umbral_minimo"]]