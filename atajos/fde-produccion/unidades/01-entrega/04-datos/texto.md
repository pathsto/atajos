**Caso ficticio.** Una sodería guarda los pedidos en una planilla. Los repartidores marcan las entregas en una app que avisa por **webhook**: apenas alguien marca una entrega, la app le manda sola un mensaje al sistema de la oficina.

La planilla dice 05/03/2026. La app dice 03/05/2026. ¿Es el mismo día?

## Preguntale a quien carga {ejemplo}

La oficina escribe primero el día. La app, primero el mes. Las dos fechas son el 5 de marzo, y mirando solo los números no se podía saber.

Más abajo hay dos renglones P-102 idénticos. ¿Son dos pedidos? La oficina cuenta que nunca repite un número, así que es uno cargado dos veces.

Las dos respuestas estaban en cómo trabaja la gente, no en la tabla.

## Unir sin inventar

Escribí las fechas de una sola manera, como 2026-03-05. Usá el número de evento para procesar cada aviso una vez. Si un aviso no dice a qué pedido corresponde, proponé la coincidencia y marcala como inferida.

Si hay dos coincidencias posibles, dejala sin resolver y anotá a quién preguntarle. Una fila vacía avisa que falta algo. Una fila mal completada, no.

## Para llevarte {llevarte}

==Cada fila unida dice si está confirmada, inferida o sin resolver.== Así quien la use sabe qué puede afirmarle al cliente.
