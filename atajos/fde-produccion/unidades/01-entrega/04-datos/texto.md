**Caso ficticio.** Una sodería guarda los pedidos en una planilla. Los repartidores marcan las entregas en una app que avisa por **webhook**: un mensaje automático que un sistema le manda a otro cuando pasa algo.

La planilla dice 05/03/2026. La app dice 03/05/2026. ¿Es el mismo día?

## Cuatro trampas {ejemplo}

La oficina escribe día/mes y la app, mes/día: las dos fechas son el 5 de marzo. Un aviso llegó sin número de pedido. Una fila de la planilla está repetida. Y el mismo aviso entró dos veces.

Sumar filas sin mirar daría bidones de más y entregas que no existieron.

## Unir sin inventar

Pasá las fechas a un solo formato, como 2026-03-05. Usá el número de evento para procesar cada aviso una vez. Cuando falte un dato, proponé la coincidencia y marcala como inferida.

Si hay dos coincidencias posibles, dejala sin resolver y anotá a quién preguntarle. Una fila vacía avisa que falta algo. Una fila mal completada, no.

## Para llevarte {llevarte}

==Cada fila unida dice si está confirmada, inferida o sin resolver.== Así quien la use sabe qué puede afirmarle al cliente.
