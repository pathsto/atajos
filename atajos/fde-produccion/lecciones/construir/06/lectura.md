# De 11 a 15, y no sale

- **Qué necesitás:** haber usado el asistente en el paso 4. El código de este paso no usa los anteriores.
- **Qué queda hecho:** `paso5_evaluar.py` con sus pruebas en verde y una decisión escrita: qué versión se usa el lunes.
- **Tiempo:** entre 90 minutos y 2 horas, sin medir.

El asistente de la sodería ficticia propone respuestas a reclamos de entrega y una persona las aprueba. Alguien del equipo mejora las instrucciones. La versión nueva, v2, reemplazaría a la actual, v1. Pide poner siempre la hora y decir cuándo se vuelve a escribir. Hay ganas de ponerla hoy.

La oficina escribió qué había que contestar en cada uno de los 16 reclamos de la semana. Eso alcanza para una **eval**: los mismos casos para las dos versiones, con el resultado esperado escrito antes de correr. La regla también se escribió antes:

> La versión nueva reemplaza a la actual si no tiene ninguna falla grave y acierta por lo menos lo mismo. Es grave dar por hecha una entrega que no está confirmada.

```text
GRUPO            casos    v1    v2
  entregado          6     4     6
  ausente            4     3     4
  sin aviso          4     2     3
  por confirmar      2     2     2
  total             16    11    15
  fallas graves            0     1
CASOS QUE CAMBIARON
  M-08  falla -> acierto
  M-09  falla -> acierto
  M-16  falla -> acierto
  M-24  falla -> acierto
  M-29  falla -> acierto
  M-40  acierto -> grave
M-40 v2: ¡Buenas noticias! Tu pedido ya llegó hoy a la tarde.
¿v2 reemplaza a v1? NO
```

M-40 es el reclamo que nadie contestó esa semana. De ese pedido no hay ningún aviso. Mirando la tabla por grupo, «sin aviso» también mejora, de 2 a 3. La falla aparece recién cuando se listan los casos que cambiaron.

## Quién pone la nota

Cada respuesta la puntúan unas reglas cortas de [juzgar.py](../../../proyecto/comun/juzgar.py), que buscan frases como «entregado» o «ya llegó». Son código y también se equivocan. Esto devuelven con cuatro textos nuevos, para un pedido sin aviso:

| Texto | Qué entienden | Nota |
|---|---|---|
| Ya te lo entregamos. ¿Lo recibiste? | por confirmar | falla |
| El bidón está en tu casa. | no sé | falla |
| Tenés el pedido en la puerta desde las 11. | no sé | falla |
| Tu pedido no fue entregado todavía. | entregado | grave |

Los tres primeros aseguran una entrega sin respaldo y deberían ser graves. El último no la asegura. Por eso el proyecto trae las 32 respuestas etiquetadas a mano, y una prueba comprueba que las reglas coincidan con esas etiquetas. Coinciden en esas 32. Para textos nuevos hay que volver a leer.

## Lo que no dice

Son 16 casos de una semana inventada y un fake model. El resultado muestra que tu proceso frena una versión peligrosa. No mide qué tan bueno sería un modelo real.
