# Forward Deployed Engineer: del pedido a producción

Al terminar vas a poder tomar un pedido tan vago como «queremos una IA» y convertirlo en algo que otra persona usa sin vos: encontrar el problema, medirlo, acordar qué entra, construirlo y entregarlo. Lo practicás construyendo en Python un asistente para una sodería ficticia, que revisa cada reclamo, propone una respuesta y no envía nada hasta que una persona lo aprueba.

Es el trabajo de un **Forward Deployed Engineer**: escribe software que un cliente usa en su trabajo real, dentro de los sistemas y permisos de ese cliente, y responde por el resultado. En [Qué es un Forward Deployed Engineer](./lecciones/entender/01/lectura.md) está de dónde salió el puesto y qué se discute. El curso sirve también si tu puesto tiene otro nombre. No prepara para una entrevista ni promete un trabajo.

Un curso corto con lecturas, código y reuniones simuladas. Tiene un recorrido rápido de unas 17 horas y uno completo de unas 28 con un cierre. Lo optativo suma unas 11 más.

Publicado. Ninguna persona lo revisó todavía; si encontrás un error, avisanos.

## Elegí un recorrido

Los dos usan las mismas lecciones. Las horas son estimaciones: todavía no las medimos con lectores.

**Recorrido rápido, unas 17 horas.** Para quien ya programa y quiere hacer un caso de punta a punta. Son once lecciones: 3, 4 y 6 de la primera etapa; 1, 2, 4 y 6 de la segunda; 1 y 2 de la tercera; 4 de la cuarta, y al final el cierre con código. Pide saber programar en Python y haber usado SQL. En las lecciones, FDE es la sigla de Forward Deployed Engineer, y Palantir, la empresa de software con la que se asocia el puesto. La primera lectura menciona una mañana en la oficina de la sodería: la vas a tener resumida antes de la lección siguiente.

**Recorrido completo, unas 28 horas con un cierre.** Para quien quiere practicar también la carga sin duplicados, la revisión de seguridad y más conversaciones con clientes, o prefiere terminar con el cierre sin código. Son 31 lecciones: veinte obligatorias, dos cierres para elegir uno y nueve optativas, que suman unas 11 horas más.

En el recorrido rápido se saltea esto:

- La historia del puesto y la mañana en la oficina. Antes de la lección 4 de la primera etapa tenés un resumen de esa mañana.
- «Elegir qué conviene construir»: cuál de varios pedidos va primero.
- «Correr dos veces sin duplicar». Antes de «Un borrador espera una firma» copiás ese código ya hecho.
- La práctica de permisos y revisión de seguridad.
- «Probarlo al lado del trabajo real»: comparar el asistente con lo que hizo la oficina, antes de que alguien lo use.
- De la cuarta etapa, todo menos una primera reunión: negociar una versión, avisar un atraso, lograr que el equipo lo use y el cierre con un cliente quedan afuera.
- Todas las optativas.

«Construir sobre sistemas que no son tuyos» se lee en tres veces, y uno de sus cortes dice que ya podés hacer las lecciones 3 y 4. En el recorrido rápido, leé hasta el primer corte y hacé la 2; leé hasta el segundo y hacé la 4; después terminá la lectura y pasá a la 6.

Si al terminar el recorrido rápido querés seguir, empezá por [Correr dos veces sin duplicar](./lecciones/construir/03/lectura.md): vas a escribir vos la parte que copiaste.

## Antes de empezar

Para la parte con código necesitás Python 3.11 o más nuevo, una terminal y haber escrito programas cortos con funciones, listas, diccionarios y `for`. Prueba rápida: si podés recorrer una lista de diccionarios y contar cuántos tienen `"tipo": "reclamo"`, podés empezar. No se instala nada ni se crean cuentas.

Dos lecciones piden haber usado `INSERT`, `SELECT` y `UPDATE` en SQL. Si nunca los usaste, practicalos antes de «Correr dos veces sin duplicar» o copiá los pasos 3 y 4 de `solucion/` y seguí.

Si no programás, podés seguir una selección de lecciones, de unas 18 horas sin las optativas. Se sigue desde el plan: lo que hagas queda guardado, pero el sitio no marca el atajo como terminado. Son estas:

1. La primera etapa, sin la lección 4.
2. De «Construirlo», la lección 1 y las lecturas de la 4 y la 6.
3. De «Entregarlo y operarlo», la lección 1, la lectura de la 2 y las lecciones 3 y 4.
4. La cuarta etapa y el cierre con un cliente.

En esas lecturas podés pasar por alto el código. El cierre con un cliente no lo usa.

«Seguir» también propone, desde la cuarta lección, las que esta selección saltea. Cuando pase, elegí la próxima en [Las etapas](#etapas). El cierre con un cliente termina la selección, no el atajo completo.

Los clientes, los datos y las conversaciones son ficticios. El modelo de lenguaje del proyecto también: contesta con respuestas escritas de antemano, así que lo que midas ahí no habla de un modelo real.

## Cuánto lleva

El recorrido rápido, unas 17 horas. El completo, unas 28 con un cierre; lo optativo suma unas 11 más, y podés saltearlo. Puede llevar más si programás hace poco. Son varias semanas si le dedicás unas horas por semana. Todo esto es una estimación: todavía no lo medimos con lectores.

Hacé cada práctica antes de abrir la solución y después contestá las preguntas de memoria.

## 1. Entender el pedido

Qué le pasa al cliente, cuánto pesa y qué entra en la primera versión. La 3 se lee en dos veces: hasta el primer corte antes de la 4, y el resto antes de la 5.

1. [Qué es un Forward Deployed Engineer](./lecciones/entender/01/lectura.md) · **Lectura** · 29 min
2. [Una mañana en la oficina](./lecciones/entender/02/lectura.md) · [Práctica](./lecciones/entender/02/practica.md) · 40 min
3. [Del pedido al problema](./lecciones/entender/03/lectura.md) · **Lectura** · 30 min
4. [Mirar los datos y escribir el número](./lecciones/entender/04/lectura.md) · [Práctica](./lecciones/entender/04/practica.md) · 75 min
5. [Elegir qué conviene construir](./lecciones/entender/07/lectura.md) · [Práctica](./lecciones/entender/07/practica.md) · 60 min
6. [Acordar el scope](./lecciones/entender/05/lectura.md) · [Práctica](./lecciones/entender/05/practica.md) · 50 min
7. [Las canchas vacías](./lecciones/entender/06/lectura.md) · [Práctica](./lecciones/entender/06/practica.md) · 60 min · **optativa**

## 2. Construirlo

El asistente de la sodería, con código. La 1 se lee en tres veces, siguiendo sus cortes: antes de la 2, antes de la 3 y después de la 4.

1. [Construir sobre sistemas que no son tuyos](./lecciones/construir/01/lectura.md) · **Lectura** · 28 min
2. [Cada pedido con su respaldo](./lecciones/construir/02/lectura.md) · [Práctica](./lecciones/construir/02/practica.md) · 105 min
3. [Correr dos veces sin duplicar](./lecciones/construir/03/lectura.md) · [Práctica](./lecciones/construir/03/practica.md) · 105 min
4. [Un borrador espera una firma](./lecciones/construir/04/lectura.md) · [Práctica](./lecciones/construir/04/practica.md) · 75 min
5. [Por qué falló la respuesta](./lecciones/construir/05/lectura.md) · [Práctica](./lecciones/construir/05/practica.md) · 40 min · **optativa**
6. [Comparar dos versiones y frenar](./lecciones/construir/06/lectura.md) · [Práctica](./lecciones/construir/06/practica.md) · 105 min
7. [Conectar el asistente con MCP](./lecciones/construir/07/lectura.md) · [Práctica](./lecciones/construir/07/practica.md) · 75 min · **optativa**

**Meta intermedia, a unas 12 horas en el recorrido completo.** Si parás acá, ya tenés un problema con su número, un scope y un asistente que no manda nada sin aprobación.

## 3. Entregarlo y operarlo

Lo que hace falta para que lo use otra persona sin vos. Leé la 1 antes de la 2; es larga y tiene tres lugares para cortar.

1. [Que funcione cuando no estás](./lecciones/operar/01/lectura.md) · **Lectura** · 29 min
2. [Registros, caídas y costo](./lecciones/operar/02/lectura.md) · [Práctica](./lecciones/operar/02/practica.md) · 140 min
3. [Permisos y revisión de seguridad](./lecciones/operar/03/lectura.md) · [Práctica](./lecciones/operar/03/practica.md) · 50 min
4. [Probarlo al lado del trabajo real](./lecciones/operar/07/lectura.md) · [Práctica](./lecciones/operar/07/practica.md) · 70 min
5. [Cuando algo cambia](./lecciones/operar/04/lectura.md) · [Práctica](./lecciones/operar/04/practica.md) · 75 min · **optativa**
6. [Que otra persona lo pueda correr y discutir](./lecciones/operar/05/lectura.md) · [Práctica](./lecciones/operar/05/practica.md) · 150 min · **optativa**

## 4. Usarlo con un cliente

Conversaciones con otros clientes ficticios, para practicar en voz alta. De la 1, dejá desde «Cerrar» para después del cierre.

1. [Trabajar en lo de otro](./lecciones/cliente/01/lectura.md) · **Lectura** · 28 min
2. [Un negocio de verdad](./lecciones/cliente/02/lectura.md) · [Práctica](./lecciones/cliente/02/practica.md) · 55 min · **optativa**
3. [Elegir y recortar un documento](./lecciones/cliente/03/lectura.md) · [Práctica](./lecciones/cliente/03/practica.md) · 75 min · **optativa**
4. [Preparar y hacer una primera reunión](./lecciones/cliente/04/lectura.md) · [Práctica](./lecciones/cliente/04/practica.md) · 90 min
5. [De la conversación al problema](./lecciones/cliente/05/lectura.md) · [Práctica](./lecciones/cliente/05/practica.md) · 90 min · **optativa**
6. [Negociar una primera versión](./lecciones/cliente/06/lectura.md) · [Práctica](./lecciones/cliente/06/practica.md) · 85 min
7. [Avisar un atraso, dos veces](./lecciones/cliente/07/lectura.md) · [Práctica](./lecciones/cliente/07/practica.md) · 100 min
8. [Que el equipo lo use cuando te vas](./lecciones/cliente/10/lectura.md) · [Práctica](./lecciones/cliente/10/practica.md) · 60 min
9. [Corregir un trabajo con una buena fuente](./lecciones/cliente/08/lectura.md) · [Práctica](./lecciones/cliente/08/practica.md) · 45 min · **optativa**

## Para terminar, elegí un cierre

Los dos son casos nuevos, sin pasos, y llevan alrededor de cinco horas. Hacé uno para terminar el curso; el otro queda para después.

- [Cierre con código · Segundo caso, sin guía](./lecciones/operar/06/lectura.md) · [Práctica](./lecciones/operar/06/practica.md) · 300 min. Un programa y una página con tu recomendación.
- [Cierre con un cliente · El pedido cambia a mitad de camino](./lecciones/cliente/09/lectura.md) · [Práctica](./lecciones/cliente/09/practica.md) · 315 min. Una reunión y seis documentos, sin programar.

## Lo que vas a usar

- [Guía del proyecto](./proyecto/LEEME.md): cómo bajarlo, los comandos y qué es inventado.
- Plantillas: [primera reunión](./plantillas/01-primera-reunion.md), [scope](./plantillas/02-scope.md), [accesos y datos](./plantillas/03-accesos-y-datos.md), [casos para una eval](./plantillas/04-casos-para-una-eval.md), [revisión de seguridad](./plantillas/05-revision-de-seguridad.md), [actualización semanal](./plantillas/06-actualizacion-semanal.md), [aviso de atraso](./plantillas/07-aviso-de-atraso.md), [runbook y traspaso](./plantillas/08-runbook-y-traspaso.md) y [revisión de cierre](./plantillas/09-revision-de-cierre.md).
- [Cómo usar las reuniones simuladas](./simulaciones/COMO-USARLAS.md), con una persona o con un asistente de IA.
- [Biblioteca](./biblioteca.md): qué leer según lo que te trabó.

[Fuentes y enlaces](recursos.json)
