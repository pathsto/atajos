# Una plantilla es para alguien

Vas a terminar con cuatro documentos elegidos, una actualización que otra persona pueda leer en un minuto y un pedido de accesos completo.

**Necesitás:** un editor de texto y una carpeta nueva, `practica-cliente/`. No hace falta saber nada de antes.
**Tiempo:** unos 75 minutos, con un corte marcado en la práctica. Es una estimación nuestra; todavía no la medimos.

Una plantilla sirve si ayuda a una persona a decidir algo. Antes de abrir una, contestá: ¿quién la va a leer y qué va a hacer después?

**Scope** es lo que entra y lo que no entra en una versión. Una **eval** compara las respuestas con casos escritos de antemano. Un **runbook** es una guía para resolver una falla conocida.

| Etapa | Lo que pasa | Plantilla |
|---|---|---|
| Entender | Vas a hablar por primera vez con quien pidió algo | [Guía de la primera reunión](../../../plantillas/01-primera-reunion.md) |
| Entender | Ya entendiste el problema y hay que acordar qué entra | [Hoja de scope](../../../plantillas/02-scope.md) |
| Entender | Necesitás datos o permisos de otra persona | [Pedido de accesos y datos](../../../plantillas/03-accesos-y-datos.md) |
| Construir | Querés saber si algo funciona antes de salir o de cambiarlo | [Casos para una eval](../../../plantillas/04-casos-para-una-eval.md) |
| Entregar y operar | Va a tocar datos ajenos o actuar en un sistema | [Revisión de seguridad](../../../plantillas/05-revision-de-seguridad.md) |
| Todas | Terminó una semana de trabajo | [Actualización semanal](../../../plantillas/06-actualizacion-semanal.md) |
| Todas | Sabés que no llegás a una fecha | [Aviso de atraso con opciones](../../../plantillas/07-aviso-de-atraso.md) |
| Entregar y operar | Otra persona se va a hacer cargo | [Runbook y traspaso](../../../plantillas/08-runbook-y-traspaso.md) |
| Entregar y operar | Terminó el trabajo y querés saber si valió la pena | [Revisión de cierre](../../../plantillas/09-revision-de-cierre.md) |

Cada archivo dice cuándo no usarlo y trae un ejemplo completo de un taller ficticio. La etapa es la primera en la que conviene abrirlo: la revisión de seguridad, por ejemplo, se empieza a llenar apenas pedís accesos.

## Recortar

Copiá la plantilla y hacele tres preguntas a cada renglón:

1. ¿Quién lo va a usar?
2. ¿Qué decisión cambia si este dato cambia?
3. ¿Qué pasa si lo borro?

Si nadie lo usa y no pasa nada, borralo. Si le sirve a otra persona, movelo a otro documento.

## Un ejemplo

Una florería ficticia te pide un formulario que ordene los pedidos de ramos. Vas a leer una planilla de precios que es pública y no vas a guardar datos de nadie. Tomás la plantilla de accesos y te queda así:

| Renglón | Decisión |
|---|---|
| Qué necesito: leer la planilla de precios | Queda: es el pedido |
| Quién puede darlo y para cuándo | Queda: sin eso, no llega |
| Qué datos personales incluye | Queda en una línea: «Ninguno. Lo revisé el lunes» |
| Cómo enmascarar los datos | Se borra: no hay qué enmascarar |

Que un renglón parezca obvio no alcanza para borrarlo. «Ninguno» le contesta a quien tiene que autorizar.
