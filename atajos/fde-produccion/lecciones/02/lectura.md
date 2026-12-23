# Cuarenta mensajes en una mañana

La dueña de la sodería ficticia pide un bot que conteste WhatsApp. Dice que tardan en responder y que por eso se van clientes. Empezás por el **discovery**, la etapa para entender el problema antes de construir. Pasás una mañana al lado de quien atiende y anotás cada mensaje.

| Tipo de mensaje | Cantidad | Minutos de trabajo por mensaje |
|---|---:|---:|
| Hacer un pedido | 22 | 1 |
| Preguntar precio u horario | 10 | 1 |
| Reclamar una entrega que no llegó | 8 | 9 |

Antes de seguir, elegí qué fila atacarías primero.

## La fila más larga engaña

Los pedidos son más de la mitad de los mensajes y suman 22 minutos. Las consultas suman 10. Los reclamos son 8 × 9 = 72 minutos. Sobre un total de 104, se llevan el 69 %.

Un bot que contestara a la perfección precios y horarios ahorraría como mucho 10 minutos esa mañana. Podría lucirse en una demo y dejar igual a quien espera su bidón.

## Qué viste y qué te contaron

Para contestar un reclamo, la oficina busca el pedido en su planilla, busca la entrega en la app de los repartidores y, si no coinciden, llama por teléfono. Medís también cuánto esperó cada persona hasta recibir una respuesta sobre su entrega, en minutos:

35, 50, 60, 70, 90, 120, 150, 240

Con ocho valores, la mediana es el promedio de los dos del medio: (70 + 90) ÷ 2 = **80 minutos**. La mitad esperó eso o más.

Ahora separá las frases por su respaldo:

- **Lo viste:** cada reclamo obliga a cruzar dos sistemas.
- **Lo mediste:** 80 minutos de mediana, en ocho reclamos de una sola mañana.
- **Te lo contaron:** los clientes se van por la demora. Nadie revisó cuántos se fueron ni por qué.

## La frase que te llevás

> Quien reclama una entrega espera una mediana de 80 minutos porque la oficina cruza a mano dos sistemas y llama al repartidor. Medimos una mañana. Falta saber si esa espera hace perder clientes.

La frase no menciona ninguna herramienta. Deja abiertas varias salidas, incluso una sin IA: que las dos planillas se vean juntas. La guía de servicios del gobierno británico propone lo mismo cuando un equipo recibe una solución ya definida: cuestionarla y volver a formularla como un problema.

Cinco preguntas sirven para casi cualquier visita. ¿Quién hace esto hoy? ¿Me mostrás el último caso? ¿Cuánto tardó? ¿Qué pasó cuando salió mal? ¿Quién tiene que estar de acuerdo para cambiarlo?
