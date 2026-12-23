# Seguir un reclamo y mirar qué deja

En la sodería ficticia, un cliente escribe por un bidón que no llegó. El asistente busca el pedido, busca el aviso de entrega y redacta un borrador. Una persona lo lee y lo envía. Seguí ese recorrido y anotá en cada paso qué dato aparece y qué podría salir mal.

## Qué queda registrado

Cuando algo falla se reconstruye el caso con el **log**, el registro de lo que hizo el sistema. Para eso no hace falta guardar todo.

| Dato | ¿Al log? | Por qué |
|---|---|---|
| Número de pedido, hora, duración, resultado | Sí | Permiten encontrar el caso y medir |
| Versión del modelo y de las instrucciones | Sí | Explican por qué cambió una respuesta |
| Teléfono y dirección | No | Ya están en el sistema de pedidos, con su propio acceso |
| Texto completo del mensaje | No | Puede traer cualquier dato personal |

La guía de OWASP sobre registros recomienda quitar, enmascarar o proteger los datos personales sensibles, y evaluar lo mismo con nombres, teléfonos y correos. El número de pedido también lleva a una persona si alguien puede consultar la planilla. Por eso el log tiene acceso limitado y fecha de borrado.

## La cuenta con la que entra

El asistente necesita leer dos cosas: pedidos y avisos. Su cuenta recibe solo eso. Es el **mínimo privilegio**: si la tarea se puede hacer sin un permiso, la cuenta no lo tiene. No escribe en la planilla, no ve las deudas y no envía mensajes.

OWASP describe el riesgo de darle a un sistema con modelos más funciones, permisos o autonomía de los que necesita. También recomienda que una persona apruebe las acciones de mucho impacto. Acá ningún mensaje sale sin que alguien lo lea, y el asistente no tiene permiso para modificar ni borrar.

¿Y si un cliente escribe algo que el modelo toma por una indicación? Marcar ese texto como contenido externo ayuda, pero OWASP aclara que no se sabe si existe un método infalible. Entonces la pregunta útil es qué pasaría si el modelo le hiciera caso. En la sodería, a lo sumo saldría un borrador raro, y quien lo lee lo descarta.

## Diez segundos sin respuesta

Si el modelo no contesta en 10 segundos, la pantalla deja de esperar y muestra el pedido y el último aviso con su hora, sin borrador. La oficina escribe la respuesta. Tarda más y sigue trabajando.

Si falla la consulta de avisos, la situación es otra. Falta el dato. La pantalla dice «No pudimos consultar los avisos» y la oficina llama al repartidor. Mostrar el último estado sin su hora haría pasar un dato viejo por actual.

## Una prueba que otro pueda repetir

A quien revisa la seguridad mostrale el recorrido y, en cada lugar donde algo se frena, una prueba que pueda repetir. «Desde el asistente intentamos modificar un pedido de prueba y el sistema lo rechazó» sirve más que «el acceso es seguro».
