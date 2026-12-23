El equipo de la sodería ficticia presenta esta nota para la revisión de seguridad. El asistente lee pedidos y avisos, y redacta borradores que la oficina envía. La nota suena segura y tiene **tres errores**.

1. El **log**, que es el registro del sistema, guarda número de pedido, hora, duración y resultado. Solo lo lee soporte.
2. En una copia del log cambiamos cada número de pedido por un código, y guardamos aparte la tabla que los une. Así deja de tener datos personales y la puede ver cualquiera.
3. La cuenta del asistente lee pedidos y avisos. No puede modificarlos ni ver las deudas de los clientes.
4. La oficina aprueba una vez, al empezar el turno, y esa aprobación vale para los envíos de la mañana.
5. Las instrucciones prohíben borrar pedidos. Por eso el asistente puede usar también la cuenta de mantenimiento.
6. Si el modelo no responde en 10 segundos, se ve el pedido con su último aviso y la hora. La oficina escribe la respuesta.
7. Si falla la consulta de avisos, la pantalla lo dice y no aparece ningún borrador. La oficina llama al repartidor.
8. El log y sus copias se borran a los 30 días. Una persona del equipo comprueba cada mes que haya ocurrido.

Entregá lo siguiente:

- Los tres errores. Para cada uno, el daño concreto que permite y la corrección.
- Una prueba para cada corrección, con el resultado que esperás ver. Usá datos de prueba, nunca los de un cliente.
- Si solo se pudiera corregir uno antes de la reunión, cuál elegirías y por qué. Después decidí si el asistente puede salir con los otros dos pendientes.
- Las filas «Permisos», «Acciones» y «Registros» de la [plantilla](../../../plantillas/05-revision-de-seguridad.md), completadas para la sodería. Poné «Cerrado» solo si hay una prueba hecha.
