# Viernes a la tarde, sin modelo

- **Qué necesitás:** los pasos 1 a 5 completos. El 5 solo hace falta para que pasen todas las pruebas juntas.
- **Qué queda hecho:** el asistente entero con tu código, un registro sin datos personales y un runbook probado usando solo lo que está escrito.
- **Tiempo:** entre 2 y 3 horas, sin medir.

El asistente funciona mientras lo mirás. El lunes lo va a usar la oficina sin vos. Elsa, que queda a cargo, va a encontrar un reclamo sin borrador. Con eso alcanza para ver qué le falta al programa.

## Una línea por llamada

Una línea por cada vez que se le pidió un borrador al modelo:

```text
{"momento": "2026-10-06 14:30", "mensaje": "M-17", "pedido": "P-320", "version": "v1", "resultado": "ok", "tokens_entrada": 335, "tokens_salida": 27}
```

`momento` es la hora de la llamada. `ver.py` simula la semana y supone que se llama cuando llega el mensaje; el asistente usa el reloj de tu computadora.

Cada línea es una llamada. Un reclamo que se intentó tres veces deja tres. Para saber cuántos quedaron sin borrador, Elsa cuenta los números de mensaje distintos que no tienen ninguna línea `ok`. Si uno le llama la atención, busca M-17 en el sistema de mensajes, donde ya se controla quién entra.

En ese reclamo el cliente escribió otro teléfono dentro del texto: «Llamame al 000-555-0199». Guardar el mensaje completo habría copiado un dato personal que no estaba en ninguna columna.

Hay dos formas de armar esa línea. Una lista de campos **prohibidos** saca nombre, teléfono y texto, y deja pasar la dirección que alguien agregue el mes que viene. Una lista de campos **permitidos** deja afuera lo que no conoce. Los mensajes de error también quedan afuera: suelen traer adentro el dato que falló.

El número de pedido todavía lleva a una persona si alguien puede consultar la planilla. El registro necesita acceso limitado y fecha de borrado.

## A los diez segundos sigue una persona

El programa espera 10 segundos como máximo. Ese es el **timeout**. Si el modelo tarda más o no hay conexión, la pantalla muestra el estado y la hora, sin borrador, y la oficina escribe.

```text
MODELO CAÍDO
  sin respuesta   16
  Lo que ve la oficina: P-303, entregado, 2026-10-05 10:05
```

La parte más útil, unir los dos sistemas, no depende del modelo. Se atrapan solo esas dos fallas. Un `KeyError` es un error tuyo y, si lo escondés detrás de «sin respuesta», nadie lo va a arreglar.

## Decir por qué se dividió

```text
SEMANA NORMAL
  ok              15
  sin respuesta    1
  costo: 25,45 pesos; 1,59 por reclamo; 0,42 por pedido
```

El **token** es la unidad en que los proveedores cobran el texto que entra y sale. Acá los tokens y los precios son inventados. La cuenta es la real: se suman todas las llamadas, incluso las de borradores que nadie usó. La que no contestó figura en 0 porque no sabemos cuánto consumió, así que 25,45 es un mínimo.

El costo por pedido divide por los 60 pedidos de la semana. Es el que la dueña puede comparar con lo que gana en cada uno. Decí siempre por qué dividiste.

## Una guía para cuando no estés

Un **runbook** es una guía para resolver una situación conocida sin llamar a quien construyó el sistema. Este es para otra falla: el modelo anda y lo que no contesta es la app de entregas. La pantalla de la sodería dice «No pudimos consultar los avisos» y tiene un botón «Reconectar», que nuestro programa no trae.

1. **Reconocerla.** El cartel aparece en dos reclamos seguidos.
2. **Mientras tanto.** Contestar llamando al repartidor. No usar el último estado que quedó en pantalla.
3. **Probar.** Abrir la app de entregas desde la oficina. Si no abre, llamar a su soporte.
4. **Si la app abre,** apretar «Reconectar» una vez y esperar dos minutos.
5. **Comprobar.** Buscar en la app la entrega más reciente, posterior al corte, y ver que acá aparezca con la misma hora.
6. **Si sigue igual,** avisar a Elsa con la hora y el número de pedido.

El paso 5 importa tanto como el 4. Que el cartel desaparezca no muestra que hayan vuelto a entrar avisos.
