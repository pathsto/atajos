# Lista para la revisión de seguridad

**Cuándo:** etapa de entregar y operar. Empezala al pedir accesos y cerrala antes de salir.
**No la uses** para reemplazar a quien revisa la seguridad del cliente ni para declarar que algo cumple una ley: sirve para llegar preparado a esa charla.

Empezala el primer día. En «Prueba» va algo que hiciste, con su resultado. «Es seguro» no cuenta. Si un tema no aplica, escribí por qué.

```markdown
# Revisión de seguridad · <sistema> · <fecha> · Revisa: <nombre>

| Tema | Pregunta | Nuestra respuesta | Prueba y resultado | Estado |
|---|---|---|---|---|
| Datos | ¿Qué datos personales usa y cuáles sobran? | | | |
| Proveedores | ¿A qué empresas les llegan, cuánto los guardan? | | | |
| Permisos | ¿Quién puede entrar y qué puede leer, cambiar o enviar cada cuenta? | | | |
| Texto ajeno | ¿Qué daño haría si toma por orden un texto que lee? | | | |
| Acciones | ¿Qué necesita la aprobación de una persona? | | | |
| Registros | ¿Qué se guarda, quién lo ve, cuándo se borra? | | | |
| Fallas | ¿Qué ve la gente cuando algo no responde? | | | |
| Salida | ¿Cómo se apaga y quién quita los accesos? | | | |

Puede salir si: <qué filas tienen que estar cerradas>
Pendiente: <qué, quién, para cuándo>
```

## Ejemplo completo

Caso ficticio: un taller de electrodomésticos tiene una pantalla con el estado de cada reparación. El sistema prepara un mensaje y Tomás, del mostrador, lo aprueba. Nora lleva las planillas. Las preguntas son las de la plantilla.

**Revisión de seguridad · Estado de las reparaciones · miércoles 10 de marzo de 2027 · Revisa: Nora**

| Tema | Nuestra respuesta | Prueba y resultado | Estado |
|---|---|---|---|
| Datos | Al modelo le llegan la nota y el número de reparación. El teléfono lo agrega el programa al final | Revisamos 10 pedidos al modelo: ninguno traía un teléfono | Cerrado |
| Proveedores | La nota va al servicio del modelo | Falta leer cuánto tiempo la guarda | **Pendiente** |
| Permisos | Entran Tomás y Nora, cada uno con su usuario. La planilla, solo lectura | Probamos entrar sin usuario y cambiar una fila de prueba: las dos cosas, rechazadas | Cerrado |
| Texto ajeno | Una nota mal interpretada podría proponer otro estado. No puede enviar nada | Un borrador sin aprobar quedó sin salir | Cerrado |
| Acciones | Tomás aprueba cada mensaje. Si el texto cambia, vuelve a aprobar | Cambiamos un borrador aprobado: volvió a pedir aprobación | Cerrado |
| Registros | Número de reparación, hora, estado y quién aprobó. 30 días | Buscamos un teléfono de prueba: no apareció | Cerrado |
| Fallas | Se ve la nota original con su hora, sin borrador | Cortamos la conexión con el modelo: la nota siguió visible | Cerrado |
| Salida | Nora quita la cuenta de lectura y detiene los envíos | Lo hizo una vez, en 3 minutos | Cerrado |

**Puede salir si:** las ocho filas están cerradas.

**Pendiente:** Nora lee las condiciones del servicio antes del lunes 15.

*Fuentes: los temas de permisos, aprobaciones y registros siguen recomendaciones de OWASP en [Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) y [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), las dos CC BY-SA 4.0.*
