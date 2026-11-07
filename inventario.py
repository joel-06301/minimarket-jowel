def obtener_alertas_bajo_stock(productos):
    alertas = []
    for prod in productos:
        if prod["stock_actual"] < 0 or prod["umbral_minimo"] < 0:
            raise ValueError("El stock y el umbral deben ser números no negativos.")
        if prod["stock_actual"] < prod["umbral_minimo"]:
            alertas.append(prod)
    return alertas