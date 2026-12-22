**Caso ficticio.** Te toca entregar el turno de guardia. La boletería busca que la pantalla de confirmación esté disponible el 99,9 % del tiempo durante un mes de 30 días. Hasta hoy no hubo cortes. El equipo acordó pausar cambios ordinarios si agota el presupuesto.

Prepará una nota breve para quien toma el turno. Vas a necesitar una cuenta, una explicación y una prueba.

## Lo que quedó registrado {ejemplo}

El equipo publicó una configuración que omitía un campo obligatorio. Todas las copias de la pantalla cargaron ese archivo sin validarlo y dejaron de responder. La guardia restauró la versión anterior. El corte total duró 30 minutos.

Durante el corte, una persona perdió la respuesta al enviar un pago. El registro de la boletería conserva los parámetros y la clave de idempotencia que usó con Stripe. Todavía se desconoce el resultado.

## Escribí la nota

Calculá el tiempo disponible para fallas al comienzo del mes y descontá el incidente. Decidí si la regla de pausa se activó y si eso alcanza para recomendar otro despliegue.

Subrayá qué cambió y rodeá qué permitió que se cayeran todas las copias juntas. Separá la recuperación de la mejora pendiente.

## Probá tu propuesta

Diseñá en papel una prueba aislada con pagos simulados. Indicá qué debería seguir viendo quien compra si falta el campo y cómo reconocerías el reintento de una misma operación. Anotá cuándo frenarías el ensayo.

## Para llevarte {llevarte}

==Dejá una nota que la próxima guardia pueda comprobar.== Otra persona debería poder repetir tu prueba y decir si la mejora funcionó.
