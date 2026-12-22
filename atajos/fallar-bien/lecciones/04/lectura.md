# Qué mostraba la pantalla al confirmar

«La guardia se confundió de archivo». Volvé a ese instante. Tenés dos filas llamadas `mapa.csv`, una arriba de la otra, y un botón para publicar. ¿Cuál elegís para la función F8? Saber después que la primera correspondía a F7 cambia lo que parece obvio.

Un **postmortem** registra el impacto, reconstruye cómo ocurrió el incidente y deja acciones que alguien puede verificar. Google recomienda partir de que las personas actuaron con la información disponible. Eso permite investigar por qué una decisión razonable pudo dañar el servicio.

## Reconstruí la escena

Usá estos registros ficticios de la boletería. Todos los intentos eran válidos y cada fila de reservas cubre un período distinto.

| Hora | Evidencia |
|---|---|
| 19:00 | Captura de la consola. Dos nombres iguales, sin función visible |
| 19:01 | El historial muestra destino F8 y archivo de F7 aceptado |
| 19:01 a 19:06 | Se confirman 18 de 30 reservas. Las demás piden asientos ausentes en F8 |
| 19:06 | La guardia restaura el mapa anterior de F8 |
| 19:06 a 19:11 | Se confirman 25 de 25 reservas |

Escribí primero el daño. Fallaron 12 intentos de 30, un 40 % durante el tramo afectado. ¿Perdimos doce clientes? Una misma persona pudo insistir. Para hablar de personas distintas necesitarías identificar y agrupar sus intentos.

Ahora separá el disparador de lo que permitió la falla. Elegir el mapa de F7 inició el problema. La consola ocultaba la diferencia y el sistema aceptaba una función incompatible. La recuperación de las reservas tras restaurar F8 respalda esa explicación. La captura por sí sola no revela qué pensó quien eligió.

## Una acción que se pueda cerrar

El equipo de publicación mostrará la función y comparará el identificador del archivo con el destino antes de reemplazar el mapa. En una copia aislada, enviá F7 a F8. Debe verse el motivo del rechazo, seguir activo el mapa anterior y poder reservarse una ubicación conocida. Después enviá una actualización válida de F8 con un asiento nuevo y comprobá que aparezca.

¿Por qué hacer el segundo envío? Una solución que bloquea todo también supera la primera prueba. Si solo cambiás el nombre visible, probá qué pasa cuando dos archivos vuelven a llamarse igual. El control del identificador debe seguir funcionando.
