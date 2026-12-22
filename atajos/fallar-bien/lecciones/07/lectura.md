# Cuando se pierde la respuesta

Pagás una entrada y la pantalla queda esperando. La boletería ficticia tiene constancia del envío, pero desconoce el resultado. Dos historias encajan con ese silencio. La solicitud pudo perderse antes de llegar o el servidor pudo completar el pago y perderse la respuesta de vuelta. Si abandonás en el primer caso, la compra queda pendiente. Si volvés a cobrar desde cero en el segundo, podés duplicarla.

La **idempotencia** permite repetir una operación sin multiplicar su efecto. Para reconocer la misma intención después de un corte, guardá junto con la compra una clave única antes del primer envío. Así otra copia del servicio puede recuperarla si la primera se apaga.

## Seguí el registro de un simulador

En la API v1 de Stripe se envía la clave en el encabezado `Idempotency-Key` de la solicitud POST. Una vez guardados el código de estado y el cuerpo de la respuesta, la misma solicitud con esa clave obtiene el resultado guardado, incluso ante un error 500. Usar la misma clave con parámetros distintos puede provocar un error de comparación. Si la validación falla antes de iniciar la ejecución, no queda guardado ese resultado.

Para probarlo en papel usamos claves abreviadas, el mismo destino y una sola moneda. El simulador conserva todas las claves del ejercicio. Cada operación nueva válida registra un cobro y devuelve su número. Los envíos son sucesivos y el primero terminó antes de empezar el siguiente.

| Envío | Compra | Clave | Importe | Qué ve el cliente |
|---|---|---|---:|---|
| 1 | A | K1 | 40 | Se pierde la respuesta al volver |
| 2 | A | K1 | 40 | Recibe C1 |
| 3 | A | K1 | 45 | Parámetros incompatibles |
| 4 | B | K2 | 40 | Recibe C2 |

Tapá la última columna y llevá dos listas, resultados por clave y cobros efectivos. El primer envío deja K1 asociada a 40 y C1. El segundo encuentra ese resultado. El tercero intenta cambiar el importe de la misma operación y se rechaza. B es otra compra aunque cueste lo mismo. Al final hay dos cobros por **80 en total**.

## El error de cambiar de clave

Sustituí K1 por K3 solo en el segundo envío. El simulador registra otro cobro de 40 para A. Ahora hay tres cobros por 120. Esperar más entre intentos con claves nuevas produciría el mismo daño.

En un sistema real, Stripe recomienda aumentar la espera entre intentos y agregar una variación aleatoria para repartir la carga. Fijá un límite de intentos. Si reaparece un error guardado, contrastá el pedido con el registro del proveedor antes de decidir. Un 500 por sí solo deja incierto el efecto. En la API v1 las claves pueden eliminarse una vez que tienen al menos 24 horas. Tras la eliminación, reutilizar el texto de la clave puede iniciar otra operación.
