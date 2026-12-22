# Entregar la guardia con una decisión pendiente

La boletería ficticia recuperó la pantalla de confirmación. Quedan dos mensajes en la guardia. «¿Publicamos el nuevo diseño?» y «¿Qué le decimos a quien pagó y sigue esperando?». La primera respuesta depende del margen y del riesgo de repetir la falla. La segunda exige averiguar qué pasó con una compra concreta.

## Reconstruí el corte

El objetivo exige disponibilidad de la pantalla durante al menos el 99,9 % del tiempo de un mes de 30 días. No hubo cortes anteriores. La regla local pausa cambios ordinarios al agotar el presupuesto. Todas las horas corresponden al mismo día.

| Hora | Registro |
|---|---|
| 14:00 | Se publica V2 sin un campo obligatorio. Las tres copias cargan el mismo archivo sin validarlo. Empieza el corte total |
| 14:07 | Se pierde la respuesta a un pago por 60. Quedan guardados destino, parámetros y clave P9 |
| 14:12 | Reinician una copia. Vuelve a leer V2 y falla |
| 14:30 | Restauran V1. Las tres copias vuelven a mostrar confirmaciones |

Antes de seguir, anotá cuántos minutos perdió el servicio. Reiniciar una copia no interrumpió el corte. Tres copias fallando juntas tampoco triplican su duración. Fueron 30 minutos continuos. De los 43.200 × 0,001 = 43,2 minutos disponibles quedan **13,2 minutos**, o 13 minutos y 12 segundos.

## Una nota que el próximo turno pueda usar

> La regla permite cambios ordinarios. Aplazo el diseño hasta comprobar el rechazo de archivos incompletos. Repetir un corte igual excedería el margen por 16,8 minutos. V2 disparó el incidente. La carga compartida sin validación permitió que fallaran las tres copias. Restaurar V1 recuperó la pantalla. Sigue pendiente verificar el pago P9.

¿Podés prometerle una devolución a la persona que llamó? El indicador mide la disponibilidad de la pantalla. El servicio de pagos lleva su propio registro. Consultá ese registro y vinculalo con la compra. Si ya consta el cobro, recuperá el comprobante. Si hace falta repetir enseguida la solicitud a Stripe con la clave aún vigente, conservá P9, el destino y los parámetros. Si el resultado sigue incierto, dejá la compra en revisión y evitá iniciar otro cobro.

## Ensayá antes de publicar

En papel, prepará una réplica aislada con V1 y un simulador de pagos. Confirmá primero que una compra de prueba muestra su comprobante. El equipo de publicación envía V2 incompleta. Exigí rechazo con motivo y V1 activa en las tres copias. Después enviá V3 completa y buscá una marca nueva de V3 en cada copia.

El equipo de pagos simula que se pierde la respuesta después de registrar un cobro de 60. Al repetir con la misma clave y los mismos datos debe aparecer el mismo comprobante y quedar un solo cobro de 60. Ver dos respuestas idénticas sin mirar el registro dejaría sin comprobar el efecto.

Si se pierde una confirmación, entra V2 o aparece otro cobro, frená el ensayo, guardá los registros y restaurá el estado inicial. Si V3 nunca aparece, la mejora sigue pendiente aunque V2 se haya rechazado.
