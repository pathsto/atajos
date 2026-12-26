# Cuando aparecen cinco pedidos más

- **Qué necesitás:** papel, una calculadora y haber leído «Del pedido al problema».
- **Qué queda hecho:** seis pedidos de un mismo cliente ordenados, con la razón de cada lugar.
- **Tiempo:** unos 60 minutos. Es una estimación que todavía no medimos.

Un cliente rara vez trae un solo pedido. Cuando se corre la voz de que hay alguien haciendo cosas con IA, aparecen cinco más. Alguien tiene que decir cuál va primero, cuál espera y cuál no necesita un modelo.

La dueña de la sodería ficticia suma tres pedidos al de los reclamos:

- Que se contesten solas las consultas de precios y horarios.
- Saber qué clientes no pidieron este mes.
- Adivinar cuántos bidones cargar cada mañana.

Para ordenarlos usamos tres preguntas, en este orden. Son una propuesta nuestra.

## 1. ¿Qué es lo más chico que lo resuelve?

Un **modelo de lenguaje** sirve cuando hay que interpretar o escribir texto libre. Un **agente** va más lejos: el modelo decide qué pasos dar y qué herramientas usar. Antes de llegar ahí hay opciones más baratas y más fáciles de comprobar:

- **Cambiar el proceso.** A veces sobra un paso, o falta que alguien decida.
- **Algo que ya tienen.** Un producto que el cliente paga y usa a medias.
- **Una consulta.** El dato está guardado y nadie lo pidió.
- **Una regla o una plantilla.** Si pasa esto, se hace aquello.
- **Un modelo en un solo paso,** y código en los demás.
- **Un agente,** cuando no se puede escribir de antemano qué pasos hacen falta.

Mirá cada paso por separado. En los reclamos, leer «no llegó nada» pide un modelo. Buscar el pedido en la planilla es una consulta.

Con esto, dos pedidos de la dueña cambian de forma. Los precios y horarios son siempre los mismos: alcanza con una respuesta automática en la aplicación de mensajes. Saber quién no pidió es una consulta sobre un mes de la planilla.

## 2. ¿Vale la pena?

Multiplicá cuántas veces pasa por lo que lleva. Después restá lo que va a llevar **revisar** el resultado, porque ese trabajo es nuevo.

Las horas no son todo. En una semana hubo 16 reclamos. A unos 9 minutos cada uno son 144 minutos de oficina: menos de dos horas y media. Lo que pesa es otra cosa, la espera del cliente. La mediana fue de 85 minutos en los 15 que tuvieron respuesta: la mitad esperó eso o más.

Mirá también el **costo del error**: qué pasa si sale mal, quién se da cuenta y si se puede deshacer. Un horario mal informado se corrige con otro mensaje. Un pago a la cuenta equivocada, quizás no.

## 3. ¿Se puede empezar?

Hacen falta tres cosas, cada una con un nombre y una fecha:

- **Acceso** a los datos, dado por quien puede darlo.
- **Alguien que sepa cuál es la respuesta correcta** y tenga tiempo de decirlo.
- **Un responsable** que decida cuando haya dudas y se quede con esto después.

Si falta una, el pedido espera, por más horas que prometa. Por eso no conviene sumar puntos: un 10 en volumen no compensa un acceso que nadie va a dar. Primero se mira si falta algo que lo frena, y recién después se compara.

La carga de bidones espera por eso. Los datos que vimos cubren una sola semana y nadie anota cuántos bidones volvieron sin vender. Lo que se puede hacer hoy es empezar a anotarlo.

## La lista queda así

| Pedido | Qué usar | Lugar |
|---|---|---|
| Contestar reclamos | Consulta, modelo para leer y redactar, una persona que aprueba | Primero |
| Precios y horarios | Respuesta automática que ya trae la aplicación | Esta semana, sin proyecto |
| Quién no pidió | Consulta sobre un mes de planilla | Después, medio día de trabajo |
| Cuántos bidones cargar | Todavía nada: anotar lo que vuelve | Espera un mes de datos |

«Espera» lleva siempre qué tiene que cambiar y quién lo cambia. Sin eso es un «no» que nadie se animó a decir.

El orden también se revisa. Si la oficina descubre que corregir borradores lleva lo mismo que escribirlos, los reclamos pierden el primer lugar.

## Qué dicen otros

El gobierno británico publicó en 2019 una guía que trata a la IA como una herramienta más y pregunta si conviene hacer, comprar o reutilizar. Es anterior a los modelos de hoy y supone que vas a entrenar uno con tus datos. La guía para diseñar con IA de un equipo de Google sostiene que una regla simple muchas veces alcanza, y que es más fácil de explicar y mantener.

Anthropic, que vende modelos, también recomienda descartar primero lo más simple. Lo cuenta desde proyectos con empresas grandes, y uno de sus ejemplos de «algo que ya existe» es un producto suyo. Que alguien que vende modelos lo diga no quita que haya que hacer la pregunta.
