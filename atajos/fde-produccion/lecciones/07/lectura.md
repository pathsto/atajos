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

## Qué puede tocar

El asistente necesita leer dos cosas: pedidos y avisos. Su cuenta recibe solo eso. Es el **mínimo privilegio**: dar únicamente los permisos que la tarea necesita. No escribe en la planilla, no ve las deudas y no envía mensajes.

OWASP describe el riesgo de darle a un sistema con modelos más funciones, permisos o autonomía de los que necesita. También recomienda que una persona apruebe las acciones de mucho impacto. Acá, enviar, pagar y borrar quedan siempre en manos de alguien.

El texto que escribe un cliente es un dato que el sistema lee, nunca una orden. Marcarlo como contenido externo ayuda, pero no garantiza que el modelo lo trate así. Lo que limita el daño es que la cuenta no tenga permiso y que una persona mire antes de enviar.

## Qué pasa cuando no responde

Se acuerda un tiempo de espera: 10 segundos. Si el modelo no contesta, la pantalla muestra el pedido y el último aviso con su hora, sin borrador. La oficina escribe la respuesta. Tarda más y sigue trabajando.

Si falla la consulta de avisos, la situación es otra. Falta el dato. La pantalla dice «No pudimos consultar los avisos» y la oficina llama al repartidor. Mostrar el último estado sin su hora haría pasar un dato viejo por actual.

## Llevarlo a la revisión

Llevá cuatro renglones a quien revisa: datos, permisos, aprobaciones y fallas. Agregá una prueba por renglón. «Con la cuenta del asistente intentamos modificar un pedido de prueba y el sistema lo rechazó» sirve más que «el acceso es seguro».
