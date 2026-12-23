# Los tres errores

**Frase 3.** Nadie midió la espera con el asistente. Que el borrador esté listo no dice cuánto tarda la oficina en abrirlo, ni qué pasa con los 6 reclamos que necesitan una pregunta o una llamada. *Corrección:* «No medimos la espera con el asistente. Para eso haría falta un piloto».

**Frase 6.** La eval son 16 casos con un fake model. Que no haya aparecido una falla grave no muestra que no pueda ocurrir. Además, 5 de los 16 borradores estaban incompletos. *Corrección:* «No tuvo fallas graves en 16 casos. Una persona lee y aprueba cada envío».

**Frase 7.** 1,59 es el costo por **reclamo**: 25,45 ÷ 16. Por pedido son 25,45 ÷ 60 = **0,42**. *Corrección:* cambiar el número o cambiar por qué se divide.

La 1 dice de dónde sale la mediana y cuántos reclamos hubo, así que se ve que falta uno. La 2 habla de lo que estaba marcado y no promete que alcance para contestar. La 5 cuenta la versión que falló con su motivo. La 8 es cierta, y convendría agregar que el número de pedido permite llegar a una persona, por lo que el acceso se limita.

# Una página posible

> **Respuestas a reclamos de entrega** · Proyecto de práctica con datos ficticios y un fake model.
>
> **El problema.** En una semana, los 15 reclamos que tuvieron respuesta esperaron una mediana de 85 minutos. Uno quedó sin contestar. En 10 de 16, el repartidor ya había marcado qué pasó, en un sistema que la oficina consulta a mano.
>
> **Qué hace.** Une la planilla con los avisos, marca cada pedido como confirmado, inferido o sin resolver, propone una respuesta y espera a que una persona la apruebe. Se puede volver a importar sin duplicar. Si el modelo no contesta, la oficina ve el estado igual.
>
> **Qué falló.** La versión nueva de las respuestas subió de 11 a 15 aciertos sobre 16 y le dijo a alguien que su pedido había llegado, sin ningún aviso. No la usé. A mí me falló leer las fechas de la app como día/mes: no dio error, y la entrega sin número dejó de encontrar su pedido.
>
> **Qué haría después.** Volver a mirar el estado justo antes de enviar, porque un aviso puede entrar después de la aprobación. Y medir la espera en un piloto.
>
> **Correrlo.** Python 3.11 o más nuevo, sin instalar nada: `python3 probar.py` y `python3 oficina.py --persona "Tu nombre"`.

La tuya sirve si cada número se puede volver a obtener con un comando, si «qué falló» cuenta algo concreto y si alguien que no conoce el proyecto entiende el problema en la primera frase.

# «¿Ya lo podemos prender el lunes?»

Una respuesta posible: «Para que la oficina vea el estado de cada pedido al lado del reclamo, podemos empezar una prueba con una zona. Para enviar respuestas todavía falta: las que viste las escribimos nosotros, no un modelo. Antes hay que elegir uno, correr los 16 casos y otros nuevos, y que alguien de ustedes se haga cargo».

La tuya sirve si separa lo que funciona de lo que no se probó y si dice qué falta, con alguien a cargo.
