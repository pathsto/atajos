# Seis bidones que eran cinco

La oficina de la sodería ficticia quiere saber qué pasó con cada pedido. Los datos están en dos lugares: una planilla y una app que avisa por **webhook**: apenas alguien marca una entrega, la app le manda sola un mensaje al sistema de la oficina. Quien lleva la planilla confirma que escribe día/mes/año y que cada pedido real tiene un número propio. Quien administra la app confirma que usa mes/día/año.

**Pedidos, planilla de la oficina**

| Pedido | Cliente | Fecha | Bidones |
|---|---|---|---:|
| P-101 | C-07 | 05/03/2026 | 2 |
| P-102 | C-12 | 05/03/2026 | 1 |
| P-103 | C-07 | 06/03/2026 | 2 |
| P-102 | C-12 | 05/03/2026 | 1 |

**Avisos de la app, en el orden en que llegaron**

| Evento | Pedido | Cliente | Fecha | Estado |
|---|---|---|---|---|
| E-1 | P-101 | C-07 | 03/05/2026 | Entregado |
| E-2 | P-102 | C-12 | 03/05/2026 | Ausente |
| E-2 | P-102 | C-12 | 03/05/2026 | Ausente |
| E-3 | (vacío) | C-07 | 03/06/2026 | Entregado |

Intentá unirlas en un papel antes de leer cómo sigue.

## Paso a paso

**Fechas.** 05/03 en la planilla y 03/05 en la app son 2026-03-05. Los valores solos no alcanzan para saberlo, porque los dos números son menores que 13. Lo resolvió la confirmación de quienes cargan los datos.

**Fila repetida.** P-102 aparece dos veces con todo igual. Como cada pedido real tiene su número, queda una. Los bidones pedidos son 2 + 1 + 2 = **5**, no 6.

**Aviso repetido.** E-2 llegó dos veces. Es el mismo evento, así que se procesa una vez. La documentación de Stripe advierte que un mismo evento puede llegar más de una vez y sugiere guardar los identificadores ya procesados.

**Identificador faltante.** E-3 no dice qué pedido es. El cliente C-07 tiene dos, pero solo P-103 es del 6 de marzo. La coincidencia es razonable y se marca como inferida. La oficina pudo olvidarse de cargar otro pedido, y eso los datos no lo descartan.

| Pedido | Fecha | Bidones | Estado | Respaldo |
|---|---|---:|---|---|
| P-101 | 2026-03-05 | 2 | Entregado | Confirmado, E-1 |
| P-102 | 2026-03-05 | 1 | Ausente | Confirmado, E-2 |
| P-103 | 2026-03-06 | 2 | Entregado | Inferido, E-3 |

## Cuándo dos filas parecidas son distintas

Supongamos que después llega E-4: P-102, entregado, a la tarde. Tiene otro número de evento. No es una copia de E-2: el repartidor volvió y encontró a alguien. Los dos hechos ocurrieron, y el estado actual es el del más reciente.

Para decidir cuál es el más reciente mirá la hora del hecho, no el orden de llegada. Stripe tampoco garantiza que los eventos lleguen en el orden en que se generaron. Si dos horas empatan o falta una, consultá el sistema de origen.
