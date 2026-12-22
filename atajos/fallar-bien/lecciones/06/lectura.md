# Dos copias encendidas y nadie puede reservar

La boletería ficticia procesa reservas con tres instancias, es decir, tres copias en ejecución. Dos alcanzan para la carga habitual. Pero las tres leen la lista de funciones de un único lugar. Si ese dato desaparece con la primera instancia, las luces verdes de las otras dos dicen poco sobre las ventas.

En 2011 Netflix describió cómo Chaos Monkey desactivaba instancias al azar en producción durante la jornada laboral, con personal disponible. Los principios de ingeniería del caos proponen definir el comportamiento normal, compararlo con el resultado de un cambio y limitar el daño. **Hacé este ensayo en papel**, con reservas ficticias y sin conexiones a servicios reales.

## Escribí la predicción antes de ver los datos

Usá dos entornos aislados e independientes con los mismos datos iniciales y la misma carga. El de control queda intacto. Solo el experimental pierde una instancia. Cada lote contiene 20 pedidos válidos de asientos distintos. Un éxito exige una reserva confirmada y registrada exactamente una vez.

En esta prueba exigimos al menos 19 éxitos por lote en ambos entornos. Si cualquiera baja de 19, se detiene el ensayo antes del siguiente lote. Un duplicado obliga a detenerlo de inmediato. El equipo puede reponer la instancia y restaurar los datos iniciales. Sin esa posibilidad de recuperación se cancela el ensayo.

| Lote | Control | Experimental | Duplicados |
|---|---:|---:|---:|
| Inicial | 20 | 20 | 0 |
| Sin una instancia | 20 | 17 | 0 |
| Tras restaurar | 20 | 20 | 0 |

En el segundo lote el grupo experimental cayó a 17 de 20, un 85 % frente al 100 % del control. Faltaron tres confirmaciones. Frená ahí. El último lote corresponde a la comprobación de recuperación, con las tres instancias presentes.

## Qué aprendiste y qué falta

El resultado contradice la predicción para esa carga y esa instancia. Para investigar si faltó la lista compartida, buscá en los tres pedidos fallidos qué dato solicitaron y qué respuesta recibieron. Un recurso agotado podría producir el mismo recuento. Restaurar el servicio deja abierta esa duda.

Probá cambiar una celda. Si el control también hubiera dado 17, el ensayo igual se detendría. Ahora la comparación pierde fuerza porque también cambió el entorno intacto. Revisá los datos de prueba y la carga antes de atribuir la caída a la instancia perdida. Tampoco un lote perfecto demuestra resistencia a perder dos instancias.
