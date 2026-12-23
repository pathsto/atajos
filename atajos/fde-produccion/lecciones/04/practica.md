Otra semana en la misma sodería ficticia. La planilla usa día/mes/año. La app usa mes/día/año y 24 horas. Cada pedido real tiene un número propio y, si un número se repite con todo igual, es la misma fila cargada dos veces.

**Pedidos**

| Pedido | Cliente | Fecha | Bidones |
|---|---|---|---:|
| P-201 | C-03 | 08/04/2026 | 3 |
| P-202 | C-15 | 08/04/2026 | 1 |
| P-203 | C-15 | 08/04/2026 | 2 |
| P-204 | C-21 | 09/04/2026 | 4 |
| P-201 | C-03 | 08/04/2026 | 3 |
| P-205 | C-30 | 09/04/2026 | 2 |

**Avisos, en el orden en que llegaron**

| Evento | Pedido | Cliente | Fecha y hora del hecho | Estado |
|---|---|---|---|---|
| W-1 | P-201 | C-03 | 04/08/2026 10:10 | Entregado |
| W-2 | (vacío) | C-15 | 04/08/2026 11:00 | Entregado |
| W-4 | P-204 | C-21 | 04/09/2026 15:30 | Entregado |
| W-3 | P-204 | C-21 | 04/09/2026 09:20 | Ausente |
| W-1 | P-201 | C-03 | 04/08/2026 10:10 | Entregado |

Cada aviso de entrega corresponde a un solo pedido, completo.

1. Armá una fila por pedido con fecha en formato año-mes-día, bidones, estado y respaldo: confirmado, inferido o sin resolver.
2. Calculá cuántos bidones se pidieron y entre qué mínimo y qué máximo se entregaron según los avisos.
3. C-15 y C-30 reclaman. Escribí qué le podés decir a cada uno hoy y qué averiguarías antes.
