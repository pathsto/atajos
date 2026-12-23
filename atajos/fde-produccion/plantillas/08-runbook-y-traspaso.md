# Runbook y traspaso

**Cuándo:** etapa de entregar y operar, antes de irte.
**No la uses** como manual completo del sistema: un runbook resuelve una situación. Si tenés tres situaciones, hacé tres.

La primera parte es para quien está de guardia. La segunda se completa una vez, con quien se queda a cargo. Probá las dos con alguien que no las escribió. Si no hay nadie, seguilas vos otro día, usando solo lo escrito.

```markdown
# Runbook · <lo que se ve cuando pasa>

1. **Reconocerlo:** <qué se ve y dónde>
2. **Cuidar a la gente mientras tanto:** <cómo se trabaja sin esto>
3. **Mirar:** <qué comparar. Si da A, paso 4. Si da B, paso 6>
4. **Hacer:** <una acción, cuántas veces, cuánto esperar>
5. **Comprobar con un dato:** <qué tiene que coincidir con qué>
6. **Pedir ayuda:** <a quién, con qué información>

No hacer: <la acción que empeora las cosas>
Probado por <nombre> el <fecha>. Se trabó en: <…>

# Traspaso

Queda a cargo: <nombre> · Reemplazo: <nombre> · Desde: <fecha>
Lo que tiene que mirar cada semana: <…>
Accesos que recibe / accesos que se quitaron: <…>
Fallas conocidas: <…>
Cómo apagarlo sin romper el trabajo: <…>
Qué nos pueden pedir todavía y hasta cuándo: <…>
```

## Ejemplo completo

Caso ficticio: un taller de electrodomésticos tiene una pantalla con el estado de cada reparación. El sistema prepara un mensaje y Tomás, del mostrador, lo aprueba. Nora lleva las planillas.

Un **runbook** es una guía para resolver una situación conocida sin llamar a quien construyó el sistema.

**Runbook · La pantalla muestra estados viejos**

1. **Reconocerlo:** arriba dice «Actualizado hace más de 30 minutos».
2. **Cuidar a la gente mientras tanto:** contestar mirando la planilla. Si la nota no alcanza, preguntarle al técnico. No enviar mensajes desde la pantalla.
3. **Mirar:** abrir la planilla. Si no abre, el problema es la planilla: ir al paso 6. Si abre, seguir.
4. **Hacer:** apretar «Volver a leer» una vez y esperar dos minutos.
5. **Comprobar con un dato:** elegir la última nota cargada en la planilla. Tiene que estar igual en la pantalla. Si no está, ir al paso 6.
6. **Pedir ayuda:** llamar a Nora con la hora que muestra la pantalla y el número de esa reparación.

**No hacer:** borrar filas y volver a cargarlas.

Probado por Lucio, técnico, el martes 23 de marzo de 2027. Se trabó en el paso 5: no sabía cuál era la última nota. Agregamos la columna «hora» en la planilla.

**Traspaso**

- **Queda a cargo:** Nora. **Reemplazo:** Tomás. **Desde:** lunes 29 de marzo.
- **Cada semana:** contar las llamadas por estado de un día y leer cinco mensajes enviados.
- **Accesos:** Nora recibió las dos cuentas. Los nuestros se quitan el viernes 9 de abril.
- **Fallas conocidas:** notas con dos aparatos. Quedan «sin estado» y Tomás pregunta.
- **Cómo apagarlo:** detener los envíos. La planilla sigue funcionando sola.
- **Qué nos pueden pedir:** correcciones de fallas hasta el 9 de abril. Lo nuevo se conversa aparte.

*Fuente: para ampliar qué lleva un runbook, está la página [Use runbooks to perform procedures](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_ready_to_support_use_runbooks.html), de AWS.*
