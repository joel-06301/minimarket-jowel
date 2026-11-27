"""Servidor web local para el Minimarket San José (HU-02, HU-06, HU-07)."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
from typing import Any

from inventario import (
    calcular_precio_con_descuento,
    obtener_alertas_bajo_stock,
    validar_codigo_barras,
)

RUTA_CATALOGO = Path("catalogo.json")
DIR_STATIC = Path("static")

TIPOS_MIME = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
}


def cargar_catalogo() -> list[dict[str, Any]]:
    """Carga los productos desde catalogo.json o crea uno inicial."""
    if not RUTA_CATALOGO.exists():
        inicial = [
            {"nombre": "Arroz Diana 1kg", "stock_actual": 4, "umbral_minimo": 10},
            {"nombre": "Aceite Girasol 1L", "stock_actual": 15, "umbral_minimo": 8},
            {"nombre": "Leche Entera 1L", "stock_actual": 3, "umbral_minimo": 12},
            {"nombre": "Azucar Morena 1kg", "stock_actual": 20, "umbral_minimo": 10},
        ]
        RUTA_CATALOGO.write_text(
            json.dumps(inicial, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        return inicial
    return json.loads(RUTA_CATALOGO.read_text(encoding="utf-8"))


def guardar_catalogo(productos: list[dict[str, Any]]) -> None:
    """Guarda los cambios del catálogo en catalogo.json."""
    RUTA_CATALOGO.write_text(
        json.dumps(productos, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def describir_regla_descuento(
    cantidad: int, proximo_vencer: bool, es_frecuente: bool
) -> str:
    """Devuelve la descripción de la regla jerárquica aplicada (HU-06)."""
    if proximo_vencer:
        return "30 % (Prioridad 1: Producto próximo a vencer)"
    es_mayorista = cantidad >= 10
    if es_mayorista and es_frecuente:
        return "15 % (Prioridad 2: Compra al por mayor >= 10 + Cliente frecuente)"
    if es_mayorista:
        return "5 % (Prioridad 3: Compra al por mayor >= 10 unidades)"
    if es_frecuente:
        return "5 % (Prioridad 3: Cliente frecuente)"
    return "0 % (Tarifa plena — sin condiciones de descuento activas)"


class ManejadorMinimarket(BaseHTTPRequestHandler):
    """Sirve los archivos estáticos y responde los endpoints JSON de negocio."""

    def _enviar_json(self, datos: dict[str, Any], estado: int = 200) -> None:
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def _servir_archivo(self, ruta_archivo: Path) -> None:
        if not ruta_archivo.exists() or not ruta_archivo.is_file():
            self.send_error(404, "Archivo no encontrado")
            return
        contenido = ruta_archivo.read_bytes()
        mime = TIPOS_MIME.get(ruta_archivo.suffix, "application/octet-stream")
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(contenido)))
        self.end_headers()
        self.wfile.write(contenido)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/":
            self._servir_archivo(DIR_STATIC / "index.html")
        elif self.path.startswith("/static/"):
            nombre = Path(self.path).name
            self._servir_archivo(DIR_STATIC / nombre)
        elif self.path == "/api/inventario":
            catalogo = cargar_catalogo()
            alertas = obtener_alertas_bajo_stock(catalogo)
            nombres_alerta = {item["nombre"] for item in alertas}
            productos = [
                {**prod, "en_alerta": prod["nombre"] in nombres_alerta}
                for prod in catalogo
            ]
            self._enviar_json(
                {
                    "productos": productos,
                    "total": len(productos),
                    "total_alertas": len(alertas),
                    "saludables": len(productos) - len(alertas),
                }
            )
        else:
            self.send_error(404, "Ruta no encontrada")

    def do_POST(self) -> None:  # noqa: N802
        longitud = int(self.headers.get("Content-Length", "0"))
        datos = json.loads(self.rfile.read(longitud).decode("utf-8"))

        if self.path == "/api/productos":
            nombre = str(datos.get("nombre", "")).strip()
            stock = int(datos.get("stock_actual", 0))
            umbral = int(datos.get("umbral_minimo", 0))
            catalogo = cargar_catalogo()
            actualizado = False
            for item in catalogo:
                if item["nombre"].lower() == nombre.lower():
                    item["stock_actual"] = stock
                    item["umbral_minimo"] = umbral
                    actualizado = True
                    break
            if not actualizado and nombre:
                catalogo.append(
                    {"nombre": nombre, "stock_actual": stock, "umbral_minimo": umbral}
                )
            guardar_catalogo(catalogo)
            self._enviar_json(
                {"mensaje": f"Producto '{nombre}' guardado en catalogo.json."}
            )

        elif self.path == "/api/descuento":
            try:
                precio = float(datos.get("precio", 0))
                cantidad = int(datos.get("cantidad", 1))
                proximo_vencer = bool(datos.get("proximo_vencer", False))
                es_frecuente = bool(datos.get("es_frecuente", False))
                total = calcular_precio_con_descuento(
                    precio, cantidad, proximo_vencer, es_frecuente
                )
                subtotal = precio * cantidad
                regla = describir_regla_descuento(
                    cantidad, proximo_vencer, es_frecuente
                )
                self._enviar_json(
                    {
                        "subtotal": subtotal,
                        "ahorro": subtotal - total,
                        "total": total,
                        "regla": regla,
                    }
                )
            except (TypeError, ValueError) as error:
                self._enviar_json({"error": str(error)}, estado=400)

        elif self.path == "/api/codigo":
            codigo = str(datos.get("codigo", "")).strip()
            valido = validar_codigo_barras(codigo)
            formato = "EAN-8" if len(codigo) == 8 else "EAN-13"
            self._enviar_json({"codigo": codigo, "valido": valido, "formato": formato})

        else:
            self.send_error(404, "Ruta no encontrada")


def iniciar_servidor(puerto: int = 8000) -> None:
    """Inicia el servidor web local en http://127.0.0.1:8000."""
    servidor = HTTPServer(("127.0.0.1", puerto), ManejadorMinimarket)
    print(f"Interfaz web activa en: http://127.0.0.1:{puerto}")
    print("Presiona Ctrl + C para detener el servidor.")
    servidor.serve_forever()


if __name__ == "__main__":
    iniciar_servidor()