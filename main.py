"""Interfaz de consola interactiva con persistencia JSON para Minimarket San José."""

import json
from pathlib import Path

from inventario import (
    calcular_precio_con_descuento,
    obtener_alertas_bajo_stock,
    validar_codigo_barras,
)

ARCHIVO_CATALOGO = Path("catalogo.json")

CATALOGO_POR_DEFECTO = [
    {"nombre": "Arroz Diana 1kg", "stock_actual": 4, "umbral_minimo": 10},
    {"nombre": "Panela Ñeja Huilense 500g", "stock_actual": 0, "umbral_minimo": 5},
    {"nombre": "Aceite Girasol 1L", "stock_actual": 15, "umbral_minimo": 8},
]


def cargar_catalogo() -> list[dict]:
    """Carga el catálogo desde catalogo.json o crea el archivo inicial."""
    if not ARCHIVO_CATALOGO.exists():
        guardar_catalogo(CATALOGO_POR_DEFECTO)
        return [item.copy() for item in CATALOGO_POR_DEFECTO]

    contenido = ARCHIVO_CATALOGO.read_text(encoding="utf-8")
    return json.loads(contenido)


def guardar_catalogo(catalogo: list[dict]) -> None:
    """Guarda el catálogo actualizado en catalogo.json."""
    datos = json.dumps(catalogo, ensure_ascii=False, indent=2)
    ARCHIVO_CATALOGO.write_text(datos, encoding="utf-8")


def pedir_booleano(mensaje: str) -> bool:
    """Solicita al usuario una respuesta s/n y la convierte a booleano."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in {"s", "si", "sí"}:
            return True
        if respuesta in {"n", "no"}:
            return False
        print("Entrada inválida. Por favor responde 's' (sí) o 'n' (no).")


def opcion_alertas_stock(catalogo: list[dict]) -> None:
    """Muestra los productos con stock bajo y guarda nuevos productos en disco."""
    print("\n--- REVISIÓN DE BAJO STOCK (HU-02) ---")
    producto_agregado = False
    if pedir_booleano("¿Deseas agregar un producto antes de consultar? (s/n): "):
        nombre = input("Nombre del producto: ").strip()
        try:
            stock = int(input("Stock actual (entero >= 0): "))
            umbral = int(input("Umbral mínimo (entero >= 0): "))
            catalogo.append(
                {
                    "nombre": nombre,
                    "stock_actual": stock,
                    "umbral_minimo": umbral,
                }
            )
            producto_agregado = True
        except ValueError:
            print("Error: debes ingresar números enteros válidos.")
            return

    try:
        alertas = obtener_alertas_bajo_stock(catalogo)
        if producto_agregado:
            guardar_catalogo(catalogo)
            print("Producto guardado permanentemente en 'catalogo.json'.")

        if not alertas:
            print("Todo en orden: no hay productos por debajo del umbral mínimo.")
        else:
            print(f"\nSe encontraron {len(alertas)} producto(s) en alerta:")
            for prod in alertas:
                print(
                    f" - {prod['nombre']}: stock={prod['stock_actual']} "
                    f"(mínimo requerido: {prod['umbral_minimo']})"
                )
    except (TypeError, KeyError, ValueError) as error:
        if producto_agregado:
            catalogo.pop()
        print(f"Error de validación en los datos ingresados: {error}")


def opcion_calcular_descuento() -> None:
    """Solicita datos de venta y calcula el precio final con descuento."""
    print("\n--- CÁLCULO DE DESCUENTOS (HU-03) ---")
    try:
        precio = float(input("Precio unitario ($): "))
        cantidad = int(input("Cantidad de unidades: "))
        proximo_vencer = pedir_booleano("¿El producto está próximo a vencer? (s/n): ")
        es_frecuente = pedir_booleano("¿Es cliente frecuente? (s/n): ")

        total = calcular_precio_con_descuento(
            precio, cantidad, proximo_vencer, es_frecuente
        )
        subtotal = precio * cantidad
        ahorro = subtotal - total
        print(f"\nSubtotal sin descuento: ${subtotal:,.2f}")
        print(f"Ahorro aplicado:        ${ahorro:,.2f}")
        print(f"Total a pagar:          ${total:,.2f}")
    except (TypeError, ValueError) as error:
        print(f"Error en el cálculo: {error}")


def opcion_validar_codigo() -> None:
    """Solicita un código de barras y verifica si cumple EAN-8 o EAN-13."""
    print("\n--- VALIDACIÓN DE CÓDIGO DE BARRAS (HU-04) ---")
    codigo = input("Ingresa el código de barras (8 o 13 dígitos): ").strip()
    try:
        es_valido = validar_codigo_barras(codigo)
        if es_valido:
            tipo = "EAN-8" if len(codigo) == 8 else "EAN-13"
            print(f"VÁLIDO: El código '{codigo}' cumple el formato {tipo}.")
        else:
            print(
                f"INVÁLIDO: '{codigo}' no tiene 8 o 13 dígitos numéricos válidos."
            )
    except TypeError as error:
        print(f"Error: {error}")


def main() -> None:
    """Ejecuta el ciclo principal del menú en consola."""
    catalogo = cargar_catalogo()

    while True:
        print("\n==========================================")
        print("   MINIMARKET SAN JOSÉ - GESTIÓN INVENTARIO")
        print("==========================================")
        print(f"Productos registrados en catálogo: {len(catalogo)}")
        print("1. Consultar alertas de bajo stock (HU-02)")
        print("2. Calcular precio con descuento (HU-03)")
        print("3. Validar código de barras EAN-8/EAN-13 (HU-04)")
        print("4. Salir")

        opcion = input("\nSelecciona una opción (1-4): ").strip()

        if opcion == "1":
            opcion_alertas_stock(catalogo)
        elif opcion == "2":
            opcion_calcular_descuento()
        elif opcion == "3":
            opcion_validar_codigo()
        elif opcion == "4":
            print("Saliendo del sistema del Minimarket San José. ¡Hasta pronto!")
            break
        else:
            print("Opción no reconocida. Elige un número del 1 al 4.")


if __name__ == "__main__":
    main()