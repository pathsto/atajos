# La entrada que nunca llegó

En la boletería ficticia, alguien muestra una pantalla en blanco en la puerta. La guardia busca el pedido y encuentra un código HTTP 200, la señal de que el servidor informó éxito. ¿Alcanza para dejar de investigar?

Seguí el recorrido de la entrada. El servidor puede entregar una página vacía o el archivo de otra función. Para medir la tarea de quien espera en la puerta, necesitás comparar lo entregado con lo comprado. El capítulo de Google sobre niveles de servicio distingue tres decisiones que acá vamos a tomar por separado.

## Acordá qué cuenta antes de mirar el resultado

El teatro cuenta cada solicitud de descarga con una compra vigente, incluso si vence el plazo sin respuesta. Cada reintento cuenta como otra solicitud. Hay éxito si llega la entrada correcta en **hasta 5 segundos**, inclusive. La medición empieza al pedirla y termina en el dispositivo. Este es todo el registro de un mes de prueba.

| Grupo | Compra vigente | Resultado | Solicitudes |
|---|---|---|---:|
| A | Sí | Correcta en 2 s | 995 |
| B | Sí | Correcta en 5 s | 3 |
| C | Sí | Otra función en 1 s | 1 |
| D | Sí | Sin respuesta | 1 |
| E | No | Compra anulada | 4 |

Tapá la última columna e indicá qué grupos entran en cada parte de la división. E queda afuera por el estado previo de la compra. D entra aunque falte el mensaje del servidor. Si solo guardaras respuestas, esa falla desaparecería del registro.

## Tres decisiones sobre el mismo mes

- El **SLI** es el indicador observado. Llegaron a tiempo 995 + 3 entradas correctas sobre 1.000 solicitudes válidas. Da 99,8 %.
- El **SLO** es el objetivo interno. El equipo pide al menos 99,9 % por mes. Hacían falta 999 éxitos. Investigá C y D aunque arreglar cualquiera de los dos habría bastado para llegar.
- El **SLA** es el acuerdo con el teatro. En este contrato ficticio, si el mismo indicador baja del 99,5 % mensual, el teatro recibe un descuento. Este mes paga la factura completa.

Si contaras cualquier archivo recibido a tiempo, C pasaría y el tablero marcaría 99,9 %. El equipo cerraría el incidente justo cuando alguien sigue afuera con una entrada inútil.

## Probá el límite

Volvé al grupo B. Cambiá «hasta 5» por «menos de 5». ¿Qué cambia en la factura? Perdés tres éxitos y quedás en 995 de 1.000. El descuento se activa por debajo del umbral. En la igualdad todavía se paga el total. Por eso conviene escribir los dos límites con palabras antes de programarlos.
