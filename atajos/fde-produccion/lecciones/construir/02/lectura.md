# Dos pedidos y una entrega

- **Qué necesitás:** `paso1_mirar.py` completo. Si no lo hiciste, copiá el de `solucion/`.
- **Qué queda hecho:** `paso2_unir.py` con sus pruebas en verde y una lista de los 8 pedidos que alguien tiene que mirar.
- **Tiempo:** entre 90 minutos y 2 horas, sin medir.

El miércoles 7, el cliente C-19 tiene dos pedidos: P-333 y P-334. A las 11:00 la app avisa que le entregaron algo, sin número de pedido. A las 13:30 escribe: «Pedí dos veces para hoy y no entiendo qué llegó».

El programa podría asignarle la entrega al primero. Quedaría una tabla sin huecos y la oficina le aseguraría algo que nadie sabe. En este paso cada pedido sale con su **respaldo**, que dice de dónde viene lo que sabemos.

| Respaldo | Cuándo | Qué se le puede decir al cliente |
|---|---|---|
| Confirmado | Un aviso trae ese número de pedido | Lo que anotó el repartidor y la hora. Si el cliente dice otra cosa, se averigua |
| Inferido | Un aviso sin número y un solo pedido posible | «Figura una entrega. ¿La recibiste?» |
| Sin resolver | Varios pedidos posibles, o ningún aviso | Que lo estamos averiguando |

«Confirmado» quiere decir que el aviso es de ese pedido. No prueba que el pedido haya llegado: M-03 escribió «estuve en casa y nadie tocó timbre», y su aviso confirmado dice «ausente».

## Un ejemplo resuelto, en papel

Otra semana, con tres pedidos. La planilla usa día/mes/año y la app, mes/día/año.

| Pedido | Cliente | Fecha | Bidones |
|---|---|---|---:|
| P-101 | C-07 | 05/03/2026 | 2 |
| P-102 | C-12 | 05/03/2026 | 1 |
| P-103 | C-07 | 06/03/2026 | 2 |

| Evento | Pedido | Cliente | Fecha | Estado |
|---|---|---|---|---|
| E-1 | P-101 | C-07 | 03/05/2026 | Entregado |
| E-2 | P-102 | C-12 | 03/05/2026 | Ausente |
| E-3 | (vacío) | C-07 | 03/06/2026 | Entregado |

Intentá ponerle un respaldo a cada pedido antes de seguir.

P-101 y P-102 quedan **confirmados**, porque su aviso trae el número. E-3 no lo trae. C-07 tiene dos pedidos y solo P-103 es del 6 de marzo, así que P-103 queda **inferido**. La oficina pudo olvidarse de cargar otro pedido, y eso los datos no lo descartan.

## Cuáles son los pedidos posibles

Un aviso sin número trae el cliente y el día. Son posibles sus pedidos de ese día, menos los que ya tienen una entrega confirmada: el mismo pedido no se entrega dos veces.

Uno marcado «ausente» sigue siendo posible. El repartidor pudo volver más tarde y olvidarse del número. Descartarlo parece ordenado y borra una explicación que puede ser la verdadera.

## Copias que no son copias

En la planilla hay tres filas repetidas, idénticas a otra. Se deja una. Si dos filas tuvieran el mismo número de pedido y distinta cantidad de bidones, una de las dos estaría mal y el programa no puede saber cuál. Ahí tiene que frenar y mostrarlas. Quedarse con la última es elegir sin decirlo.

## Cuál de los avisos vale

P-341 tiene dos avisos distintos. En el archivo, el de las 15:30 está antes que el de las 09:20:

```text
{"evento": "E-542", "pedido": "P-341", ..., "hora": "15:30", "estado": "entregado"}
{"evento": "E-534", "pedido": "P-341", ..., "hora": "09:20", "estado": "ausente"}
```

Si el programa se queda con el último que llegó, C-19 figura ausente con el pedido en su casa. Vale el momento del hecho.
