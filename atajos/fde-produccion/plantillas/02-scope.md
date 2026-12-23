# Hoja de scope con dos lados

**Cuándo:** etapa de entender el pedido, antes de construir.
**No la uses** si todavía no viste el trabajo ni lo mediste: volvé a la [primera reunión](01-primera-reunion.md).

El **scope** es el trato sobre qué va a hacer esta versión. La hoja pone de un lado lo que hacés vos y del otro lo que hace el cliente, en el orden en que va a pasar. Si una celda queda vacía, preguntá: quizás el trato tiene un solo lado.

```markdown
# <proyecto> · versión <n> · <fecha>

| Momento | Nuestra parte | La parte de ustedes |
|---|---|---|
| Para empezar | <horas y ritmo> | <qué habilitan, quién, qué día> |
| Con cada <caso> | <qué hace el sistema> | <qué hace una persona> |
| Nunca | <el daño que no aceptamos> | <lo que no se saltea> |
| Por ahora no | <lo que pidieron y espera> | <cómo se sigue haciendo> |
| Para saber si sirvió | <medida: hoy y a cuánto queremos llegar> | <qué nos avisan si fue raro> |

La cuenta: <horas> ÷ <horas por día> = <días>, desde <el día en que se habilita>.
Termina el: <fecha>
Lo leyó y dijo que sí: <nombre, fecha>
```

## Ejemplo completo

Caso ficticio: un taller repara electrodomésticos. Elvira es la dueña, Tomás atiende el mostrador y Nora lleva las planillas. El martes 2, 18 de 30 llamadas preguntaban si un aparato estaba listo.

**Estado de las reparaciones · versión 1 · miércoles 3 de marzo de 2027**

| Momento | Nuestra parte | La parte del taller |
|---|---|---|
| Para empezar | 36 horas, a 6 por día | Nora habilita la lectura de la planilla y pide la cuenta de mensajes para el lunes 8 a primera hora |
| Con cada reparación | Mostrar el estado según la nota del técnico (14 h) y preparar un mensaje (10 h). Enviarlo cuando lo aprueben (6 h) | Tomás lee el mensaje y lo aprueba |
| Nunca | Decir «listo» si el técnico no anotó que lo probó | Aprobar sin leer |
| Por ahora no | Contestar el teléfono con IA, presupuestos, cobros | Tomás sigue atendiendo las llamadas |
| Para saber si sirvió | Contar llamadas por estado. El martes hubo 18; buscamos 9 o menos por día, en promedio | Avisar si fue una semana rara, por ejemplo por un feriado |

**La cuenta:** 14 + 10 + 6 + 6 de prueba con Tomás = 36 horas. 36 ÷ 6 = 6 días, desde el lunes 8. Termina el **lunes 15 de marzo**. Si los accesos llegan un día después, termina el martes 16.

**Lo leyeron y dijeron que sí:** Elvira y Nora, 4 de marzo.

*«Contestar el teléfono con IA» está en la hoja porque fue el pedido original. Si faltara, alguien lo esperaría el 15.*
