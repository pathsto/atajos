# «Usá mi cuenta y arrancamos hoy»

- **Qué necesitás:** haber visto cómo aprueba la oficina y qué guarda el registro.
- **Qué queda hecho:** tres errores encontrados en una nota de seguridad, cada uno con su corrección y su prueba.
- **Tiempo:** unos 50 minutos. Es una estimación que todavía no medimos.

El encargado de la sodería ficticia quiere que el asistente arranque hoy y te ofrece su propia cuenta. Con ella se leen los pedidos y también se borran. ¿La aceptás?

## La cuenta con la que entra

El asistente necesita leer dos cosas: pedidos y avisos. Pedí una cuenta que solo pueda eso. Es el **mínimo privilegio**: si la tarea se puede hacer sin un permiso, la cuenta no lo tiene. No escribe en la planilla, no ve las deudas y no envía mensajes.

Con la cuenta del encargado, una equivocación del modelo podría borrar un pedido. Una instrucción que dice «no borres» orienta. Un permiso que no existe impide.

OWASP, una fundación que publica guías de seguridad, describe el riesgo de darle a un sistema con modelos más funciones, permisos o autonomía de los que necesita.

## Si le hace caso a un texto ajeno

¿Y si un cliente escribe algo que el modelo toma por una indicación? Marcar ese texto como contenido externo ayuda, pero OWASP aclara que no se sabe si existe un método infalible. Entonces la pregunta útil es qué pasaría si el modelo le hiciera caso. En la sodería, a lo sumo saldría un borrador raro, y quien lo lee lo descarta.

## Si lo que falta es el dato

En la lección de registros y caídas, el modelo dejaba de contestar. Quedaban el estado y la hora, y la oficina escribía. Si falla la consulta de avisos es distinto, porque falta el dato. La pantalla lo dice y la oficina llama al repartidor. Mostrar el último estado sin su hora haría pasar un dato viejo por actual.

## Una prueba que otro pueda repetir

A quien revisa la seguridad mostrale el recorrido de un reclamo y, en cada lugar donde algo se frena, una prueba que pueda repetir. «Desde el asistente intentamos modificar un pedido de prueba y el sistema lo rechazó» sirve más que «el acceso es seguro».

La [lista para la revisión de seguridad](../../../plantillas/05-revision-de-seguridad.md) tiene una columna para eso. En la práctica vas a completar tres filas.
