# Tres respuestas malas, tres arreglos

- **Qué necesitás:** papel y haber visto cómo el asistente propone un borrador.
- **Qué queda hecho:** un diagnóstico para seis fallas, cada uno con una prueba que podría desmentirlo.
- **Tiempo:** unos 40 minutos. Es una estimación que todavía no medimos.

El asistente de la sodería ficticia recibe un reclamo, algunos datos y una instrucción. Devuelve un borrador que revisa una persona. Estos tres salieron mal. Son consultas de prueba, algunas fuera del **scope** de la primera versión.

| Caso | Qué recibió el modelo | Qué escribió |
|---|---|---|
| 1 | El pedido, el aviso «entregado 10:05» y «respondé en hasta 40 palabras» | El estado correcto, en 130 palabras |
| 2 | Solo la pregunta «¿cuánto sale el bidón?» | Un precio que nadie le dio |
| 3 | Una copia de los avisos de anoche | «Tu pedido está en camino». Llegó hoy a las 10:05 |

Antes de leer la explicación, tapá la tercera columna. ¿En qué casos era posible acertar con lo que había en la segunda?

## Con el dato y sin el dato

En el **caso 1** estaba todo. Falló la forma. Se empieza por las instrucciones: un ejemplo de respuesta corta y un control que cuente palabras y rechace las largas.

En el **caso 2** faltaba la lista de precios. Ninguna instrucción sobre el tono la hace aparecer. Una lista de una página se puede incluir entera. Con cientos de documentos no entra todo. Ahí conviene **RAG** (generación aumentada por recuperación): antes de cada respuesta, un buscador trae de la carpeta las pocas páginas que vienen al caso, y el modelo contesta con ellas a la vista.

En el **caso 3** el dato estaba, pero viejo. Hace falta una **herramienta**: una consulta a la app en el momento de responder. Volver a copiar los avisos una vez por día repetiría la falla cada mañana.

La guía de OpenAI sobre precisión separa los mismos dos ejes: lo que el modelo necesita saber y cómo se comporta. Recomienda empezar por el **prompt**, el texto con instrucciones y datos que recibe el modelo, y mirar por qué falló cada caso antes de elegir.

## Cuándo pensar en fine-tuning

El **fine-tuning** (ajuste fino) sigue entrenando un modelo con ejemplos de la tarea. Imaginá otra tarea: redactar partes con un formato propio que el modelo sigue perdiendo, aunque ya se lo explicaste y le mostraste varios bien hechos. Ahí puede ayudar a que el formato salga más parejo. No sirve como lista de precios: habría que volver a entrenar cada vez que cambie uno.

## Cuando no hace falta un modelo

El cliente pregunta cuánto debe. Son 2 bidones a 2.400 pesos y pagó 1.000. La cuenta es 2 × 2.400 − 1.000 = 3.800. La hace el código, y el modelo, si se usa, solo redacta la frase con el resultado ya calculado.

Anthropic aconseja buscar la solución más simple y sumar complejidad solo cuando mejora el resultado. Si un mensaje fijo como «Recibimos tu reclamo» alcanza, usá una plantilla.
