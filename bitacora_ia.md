# Bitácora de Uso de IA

## Entradas de interacción

### Entrada 1 - Definición del contrato
- **Fecha:** 07/11/2026
- **Prompt / Sugerencia:** "Ayúdame a redactar el contrato de la función para la historia HU-02 Alerta de bajo stock."
- **Decisión:** Aceptada.
- **Razón:** La definición incluye los tipos de datos exactos, ejemplos claros y cubre los casos límite requeridos en la rúbrica.
- **Verificación:** Revisión manual contra el documento de requerimientos y la rúbrica de la Semana 5.

### Entrada 2 - Generación de casos de prueba
- **Fecha:** 07/11/2026
- **Prompt / Sugerencia:** "Genera 5 pruebas automatizadas en pytest para probar la función obtener_alertas_bajo_stock."
- **Decisión:** Ajustada.
- **Razón:** La sugerencia inicial de la IA incluía la verificación de valores iguales al umbral dentro de la alerta; lo ajusté para que valores iguales NO generen alerta.
- **Verificación:** Ejecución de `pytest` en la terminal observando la prueba fallar intencionalmente (pruebas en rojo).

### Entrada 3 - Implementación base de la función
- **Fecha:** 07/11/2026
- **Prompt / Sugerencia:** "Implementa la función obtener_alertas_bajo_stock basada en el contrato y las pruebas escritas."
- **Decisión:** Aceptada.
- **Razón:** El código escrito cumple directamente con lo esperado y pasa todas las pruebas automatizadas.
- **Verificación:** Ejecución de `pytest` mostrando los 5 tests pasados en verde.

### Entrada 4 - Refactorización de la función
- **Fecha:** 07/11/2026
- **Prompt / Sugerencia:** "Refactoriza la función para hacerla más ejecutable mediante List Comprehension."
- **Decisión:** Aceptada.
- **Razón:** Simplifica la lectura del código sin romper ninguna de las reglas existentes.
- **Verificación:** Re-ejecución del comando `pytest` confirmando que todas las pruebas se mantienen en verde.

### Entrada 5 - Propuesta de agregar notificación por correo
- **Fecha:** 07/11/2026
- **Prompt / Sugerencia:** "Agrega un envío de correo electrónico automático cuando un producto esté con bajo stock."
- **Decisión:** Rechazada.
- **Razón:** Añade complejidad innecesaria y se sale del alcance acordado para el taller de la Semana 5.
- **Verificación:** Inspección del alcance definido en la HU-02.

---

## Reflexión Final
El uso del asistente de IA me permitió acelerar sustancialmente la estructuración de la documentación y los casos de prueba automatizados. Las pruebas escritas antes del código previnieron errores de interpretación sobre qué sucede cuando el stock es exactamente igual al umbral configurado. Para una próxima entrega, mantendré una delimitación estricta desde los prompts iniciales para evitar sugerencias fuera de alcance.