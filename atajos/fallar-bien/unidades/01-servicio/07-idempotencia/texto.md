Imaginá que pagás una entrada y se corta la conexión. La pantalla queda esperando. Dibujá dos historias que encajen con esa pantalla. En una, la solicitud nunca llegó. En la otra, el servidor completó el pago y se perdió la respuesta.

¿Cómo puede la boletería volver a intentarlo sin saber cuál de las dos ocurrió?

## Una clave por operación {ejemplo}

Antes del primer envío, la boletería crea y guarda una clave única para ese pago. La envía en el encabezado `Idempotency-Key` de la solicitud POST a Stripe. Si se corta la conexión, repite la solicitud con los mismos parámetros y la misma clave.

En la API v1, una vez que Stripe guarda el resultado de la ejecución, puede devolverlo de nuevo para esa clave, incluso si fue un error. Si el pedido inicial jamás llegó, el reintento puede ejecutarse por primera vez.

## Cuándo volver a intentar

La **idempotencia** permite repetir la misma operación sin multiplicar su efecto. Stripe recomienda espaciar los intentos con esperas cada vez mayores y una variación al azar para evitar que muchos clientes vuelvan juntos.

La clave tiene una vida limitada. Si pasó mucho tiempo, verificá el estado del pago antes de actuar. Para otra compra, generá otra clave.

## Para llevarte {llevarte}

==La clave identifica la intención de pagar.== Si la generás dentro de cada intento, el servidor pierde la pista que le permite reconocerlos.
