**Caso ficticio.** El asistente de una sodería prepara respuestas para los reclamos. Una sale larguísima, otra da un precio viejo y otra dice que un pedido está en camino cuando ya llegó. Alguien propone: «Hay que entrenar el modelo».

¿Las tres fallas se arreglan igual?

## Pegá el dato a mano {ejemplo}

Tomá la respuesta del precio viejo. Agregá la lista de hoy a lo que recibe el modelo y probá otra vez.

**Si acierta,** faltaba el dato y hay que hacer que llegue solo. Una **herramienta** lo consulta en el momento. Si está perdido entre cientos de documentos, **RAG** busca antes de responder y le pasa las páginas que vienen al caso.

**Si falla igual,** tenía lo necesario y lo usó mal. Ahí se trabaja el **prompt**, el texto con instrucciones y datos que recibe el modelo.

El **fine-tuning** (ajuste fino) sigue entrenando un modelo con ejemplos de la tarea. Con una lista de precios no ayuda: cada aumento obligaría a entrenar de nuevo.

## ¿Hace falta un modelo?

Sumar una deuda, comparar fechas o mandar siempre el mismo texto se resuelve con código o una plantilla. Es más barato de probar y da el mismo resultado cada vez.

## Para llevarte {llevarte}

==Antes de cambiar nada, leé qué recibió el modelo en el caso que falló.== Con eso a la vista, preguntate si vos podrías haber contestado bien.
