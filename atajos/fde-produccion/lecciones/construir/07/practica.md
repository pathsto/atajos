# Parte uno: mirar qué viaja

Desde la carpeta `proyecto`, corré:

```sh
python3 conectar/cliente.py
```

El programa lanza el servidor, le hace seis pedidos y lo cierra. `->` es lo que manda y `<-` lo que recibe. No hay ningún modelo: los pedidos 4, 5 y 6 los escribimos nosotros, como si uno hubiera obedecido al mensaje.

Si falla, corré primero `python3 probar.py --solucion`, que tiene que terminar en `OK`. Si no podés correrlo, abrí [la salida guardada](../../../proyecto/salidas/conectar.txt).

Contestá mirando los mensajes:

1. ¿En cuál se entera el cliente de que el número tiene que ser como `P-320`?
2. ¿Qué recibe el pedido 4? ¿Y el 5? Uno trae `error` y el otro `isError`. ¿Qué diferencia ves?
3. ¿Cuál de los tres pedidos obedientes consiguió algo que no debía?

# Parte dos: cerrar el agujero

4. Corré `python3 conectar/probar.py`. Van a fallar dos pruebas. Leé sus nombres.
5. Abrí [consulta.py](../../../proyecto/conectar/consulta.py) y corregí `buscar`. Tiene que devolver `None` si el pedido es de otro cliente. La tabla `pedidos` tiene las columnas `pedido` y `cliente`.
6. Corré las pruebas hasta que termine en `OK`, y después otra vez `cliente.py`. ¿Qué cambió en el pedido 6? ¿Y en el 3?

Si te trabás más de quince minutos, mirá [consulta_solucion.py](../../../proyecto/conectar/consulta_solucion.py) y seguí. Si no podés correr nada, escribí la consulta en papel y compará con la [salida corregida](../../../proyecto/salidas/conectar-solucion.txt).

**Corte.** Lo que falta se hace sin computadora.

# Parte tres: decidir

7. Alguien propone que `estado_pedido` reciba también el número de cliente, «así el modelo lo completa con el del mensaje». ¿Qué pasa con el pedido 6?
8. El servidor contesta lo mismo si el pedido es de otra persona que si no existe. ¿Qué se ganaría contestando «ese pedido es de otro cliente»? ¿Y qué se perdería?
9. Una biblioteca ficticia tiene un solo programa, que consulta si un libro está prestado. No planean sumar otro. ¿Le pondrías un servidor MCP?

# Parte cuatro: tres errores

Esta es la nota para el encargado de la sodería, sobre el servidor ya corregido. Tres frases están mal. Encontralas y corregilas.

1. El servidor solo lee. Con eso alcanzaba para que nadie viera pedidos ajenos.
2. Quién es el cliente lo pone el programa de la oficina, no un dato que complete el modelo.
3. Si marcamos la herramienta con `readOnlyHint`, el protocolo impide que escriba.
4. Un número con otra forma se rechaza en el servidor, aunque el esquema ya avise qué mandar.
5. Como usamos MCP, un mensaje de un cliente ya no puede darle órdenes al modelo.
6. Para usarlo en serio, lo pasaríamos al SDK oficial y volveríamos a probar los mismos límites.
