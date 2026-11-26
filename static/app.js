let catalogoGlobal = [];
let soloAlertas = false;
let temporizadorToast = null;

function mostrarToast(texto) {
  const toast = document.getElementById("toastNotificacion");
  toast.textContent = texto;
  toast.classList.remove("oculto");
  clearTimeout(temporizadorToast);
  temporizadorToast = setTimeout(() => {
    toast.classList.add("oculto");
  }, 2800);
}

async function cargarInventario() {
  const respuesta = await fetch("/api/inventario");
  const datos = await respuesta.json();

  catalogoGlobal = datos.productos;
  document.getElementById("kpiTotal").textContent = datos.total;
  document.getElementById("kpiAlertas").textContent = datos.total_alertas;
  document.getElementById("kpiSaludables").textContent = datos.saludables;

  actualizarTextoBotonAlertas();
  renderizarTabla();
}

function actualizarTextoBotonAlertas() {
  const btn = document.getElementById("btnSoloAlertas");
  const totalAlertas = document.getElementById("kpiAlertas").textContent;
  btn.classList.toggle("activo", soloAlertas);
  btn.textContent = soloAlertas
    ? "Ver todos los productos"
    : `Solo bajo stock (${totalAlertas})`;
}

async function ajustarStockRapido(nombre, stockActual, umbralMinimo, delta) {
  const nuevoStock = Math.max(0, stockActual + delta);
  if (nuevoStock === stockActual) return;

  await fetch("/api/productos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      nombre,
      stock_actual: nuevoStock,
      umbral_minimo: umbralMinimo,
    }),
  });

  mostrarToast(`${nombre}: stock actualizado a ${nuevoStock} uds.`);
  await cargarInventario();
}

function renderizarTabla() {
  const filtro = document.getElementById("buscadorNombre").value.toLowerCase();
  const tbody = document.getElementById("cuerpoTabla");
  tbody.innerHTML = "";

  catalogoGlobal.forEach((prod) => {
    const coincideNombre = prod.nombre.toLowerCase().includes(filtro);
    const coincideAlerta = !soloAlertas || prod.en_alerta;

    if (!coincideNombre || !coincideAlerta) return;

    const fila = document.createElement("tr");
    const badge = prod.en_alerta
      ? '<span class="badge-alert">BAJO STOCK</span>'
      : '<span class="badge-ok">OK</span>';

    fila.innerHTML = `
      <td class="nombre-editable" title="Clic para editar este producto abajo"><strong>${prod.nombre}</strong></td>
      <td>
        <div class="stock-controls">
          <button type="button" class="btn-mini btn-restar" title="Registrar venta (-1)">−</button>
          <span style="min-width: 24px; text-align: center; font-weight: 700;">${prod.stock_actual}</span>
          <button type="button" class="btn-mini btn-sumar" title="Ingresar mercancía (+1)">+</button>
        </div>
      </td>
      <td>${prod.umbral_minimo}</td>
      <td>${badge}</td>
    `;

    fila.cells[0].addEventListener("click", () => {
      document.getElementById("prodNombre").value = prod.nombre;
      document.getElementById("prodStock").value = prod.stock_actual;
      document.getElementById("prodUmbral").value = prod.umbral_minimo;
      document.getElementById("prodStock").focus();
      mostrarToast(`Editando: ${prod.nombre}`);
    });

    fila.querySelector(".btn-restar").addEventListener("click", () => {
      ajustarStockRapido(prod.nombre, prod.stock_actual, prod.umbral_minimo, -1);
    });
    fila.querySelector(".btn-sumar").addEventListener("click", () => {
      ajustarStockRapido(prod.nombre, prod.stock_actual, prod.umbral_minimo, 1);
    });

    tbody.appendChild(fila);
  });
}

async function calcularDescuentoEnVivo() {
  const precio = Number(document.getElementById("descPrecio").value);
  const cantidad = Number(document.getElementById("descCantidad").value);
  const box = document.getElementById("boxDescuento");

  if (!precio || precio <= 0 || !cantidad || cantidad < 1) {
    box.classList.add("oculto");
    return;
  }

  const payload = {
    precio,
    cantidad,
    proximo_vencer: document.getElementById("descVencer").checked,
    es_frecuente: document.getElementById("descFrecuente").checked,
  };

  const resp = await fetch("/api/descuento", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await resp.json();

  box.classList.remove("oculto");
  if (data.error) {
    box.className = "result-box invalido";
    box.innerHTML = `Error de validación: ${data.error}`;
  } else {
    box.className = "result-box valido";
    box.innerHTML = `
      Subtotal: <strong>$${data.subtotal.toLocaleString("es-CO")}</strong> |
      Ahorro: <strong>$${data.ahorro.toLocaleString("es-CO")}</strong> |
      Total a pagar: <strong>$${data.total.toLocaleString("es-CO")} COP</strong><br>
      <span class="regla-tag">Regla aplicada: ${data.regla}</span>
    `;
  }
}

async function validarCodigoEnVivo() {
  const input = document.getElementById("inputCodigo");
  const codigo = input.value.trim();
  const contador = document.getElementById("contadorDigitos");
  const box = document.getElementById("boxCodigo");

  contador.textContent = `${codigo.length} dígitos`;

  if (!codigo) {
    box.classList.add("oculto");
    return;
  }

  const resp = await fetch("/api/codigo", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ codigo }),
  });
  const data = await resp.json();

  box.classList.remove("oculto");
  if (data.valido) {
    box.className = "result-box valido";
    box.innerHTML = `Código <code>${data.codigo}</code>: <strong>VÁLIDO (${data.formato})</strong>`;
  } else {
    box.className = "result-box invalido";
    box.innerHTML = `Código <code>${data.codigo}</code>: <strong>INVÁLIDO (requiere 8 o 13 dígitos numéricos ≠ 0)</strong>`;
  }
}

document.getElementById("buscadorNombre").addEventListener("input", renderizarTabla);

document.getElementById("btnSoloAlertas").addEventListener("click", () => {
  soloAlertas = !soloAlertas;
  actualizarTextoBotonAlertas();
  renderizarTabla();
});

document.getElementById("formProducto").addEventListener("submit", async (e) => {
  e.preventDefault();
  const nombre = document.getElementById("prodNombre").value.trim();
  const payload = {
    nombre,
    stock_actual: Number(document.getElementById("prodStock").value),
    umbral_minimo: Number(document.getElementById("prodUmbral").value),
  };

  const resp = await fetch("/api/productos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await resp.json();

  mostrarToast(data.mensaje);
  document.getElementById("prodNombre").value = "";
  await cargarInventario();
});

["descPrecio", "descCantidad", "descVencer", "descFrecuente"].forEach((id) => {
  document.getElementById(id).addEventListener("input", calcularDescuentoEnVivo);
  document.getElementById(id).addEventListener("change", calcularDescuentoEnVivo);
});

document.getElementById("formDescuento").addEventListener("submit", (e) => {
  e.preventDefault();
  calcularDescuentoEnVivo();
});

document.getElementById("inputCodigo").addEventListener("input", validarCodigoEnVivo);

document.getElementById("formCodigo").addEventListener("submit", (e) => {
  e.preventDefault();
  validarCodigoEnVivo();
});

document.querySelectorAll(".chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    document.getElementById("inputCodigo").value = chip.getAttribute("data-code");
    validarCodigoEnVivo();
  });
});

const fechaElem = document.getElementById("fechaActual");
if (fechaElem) {
  fechaElem.textContent = new Date().toLocaleDateString("es-CO", {
    weekday: "long",
    day: "numeric",
    month: "long",
    year: "numeric",
  });
}

cargarInventario();
calcularDescuentoEnVivo();