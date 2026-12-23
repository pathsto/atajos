# Qué es un Forward Deployed Engineer

Esta lectura explica qué es un Forward Deployed Engineer (FDE), de dónde salió el puesto y qué problemas trae. Al terminar vas a poder leer un aviso de trabajo y decir qué parte de este oficio pide, y también reconocer cuándo el nombre tapa otra cosa.

**Tiempo:** unos 17 minutos de lectura. Las seis preguntas llevan entre 10 y 15 más. Son estimaciones: todavía no las medimos con lectores. Hay tres lugares marcados para cortar. Si una pregunta no te sale, volvé a la sección, cerrala y probá de nuevo antes de mirar la respuesta.

**Caso ficticio.** Una empresa mantiene heladeras y cámaras de frío de comercios: carnicerías, almacenes, un par de heladerías. Usa un software de agenda para repartir las visitas entre sus técnicos. Osvaldo, el gerente de operaciones, le escribe a la empresa que le vende ese software: «Queremos una IA que optimice las rutas».

La empresa del software podría contestar con una demostración, un presupuesto o un «lo anotamos para el año que viene». Manda a Renata. Durante unos meses, Renata va a trabajar con la gente de Osvaldo, mirar cómo se asignan las visitas, programar lo que haga falta dentro de los sistemas de ellos y no irse hasta que puedan usarlo un martes cualquiera sin llamarla. Después vuelve a su empresa con una lista de cosas que el producto no sabía hacer.

Renata es **Forward Deployed Engineer**, FDE. Las cinco lecturas del atajo siguen su caso. Las prácticas trabajan con otro, una sodería, así te toca pensar de nuevo en vez de copiar.

## Una definición que sirva para decidir

«Forward deployed» es una expresión militar: algo desplegado adelante, cerca de donde pasan las cosas. No hay una traducción asentada, y en los avisos en español suele quedar en inglés.

Usamos esta definición, que es nuestra y junta lo que tienen en común las fuentes que leímos:

> Un FDE escribe software que un cliente usa en su trabajo real, dentro de las condiciones de ese cliente, y responde por el resultado. Lo hace desde la empresa que vende el producto, y lo que aprende vuelve a ese producto.

Tiene cuatro partes, y cada una deja algo afuera:

- **Escribe software.** Quien solo recomienda qué construir hace otro trabajo.
- **Que se usa en el trabajo real**, lo que en el oficio se llama **producción**. Una demostración con datos inventados todavía no llegó ahí.
- **En las condiciones del cliente:** sus sistemas viejos, sus permisos, su gente ocupada. Quien programa en su oficina con datos limpios tiene otros problemas.
- **Vuelve al producto.** Es la parte más discutida. Más abajo vas a ver que muchas veces no pasa.

Una definición así no dice cómo es el puesto en cada empresa. Sirve para preguntar cuál de las cuatro partes falta cuando alguien usa el nombre.

## De dónde salió

El puesto se asocia con Palantir, una empresa de software de análisis de datos que empezó vendiéndoles a organismos de inteligencia y de defensa de Estados Unidos. Su aviso de trabajo dice que fueron los pioneros del modelo. Es la empresa hablando de sí misma, aunque en este punto coinciden las fuentes de afuera que leímos.

En qué año empezó es menos claro. The Pragmatic Engineer, el boletín de Gergely Orosz, lo ubica a principios de la década de 2010. Otra guía, de una empresa que vende preparación para entrevistas, dice 2009 y lo vincula con dos productos, uno de los cuales salió recién en 2016. First Round, un fondo de inversión, habla de «casi dos décadas». Nos quedamos con «hacia 2010» y no intentamos ser más exactos.

Nuestra lectura de por qué surgió es esta: un organismo de inteligencia difícilmente le explique a un proveedor cómo trabaja o le mande sus datos. Para saber qué necesitaba había que estar adentro. Y una vez adentro convenía que quien miraba el problema pudiera programar la solución ahí mismo, porque cada vuelta a la oficina costaba tiempo.

Palantir partió su ingeniería en dos. Al equipo de producto lo llamó «Dev» y a los que iban a los clientes, «Delta». La propia empresa lo resume así en su blog: un Dev trabaja en una capacidad para muchos clientes y un Delta trabaja en muchas capacidades para un cliente. Según Orosz, hasta 2016 hubo más FDE que ingenieros de software. Ese año salió Foundry, un producto que reunía buena parte de lo que se repetía de un cliente a otro, y muchos se pasaron a desarrollarlo.

Ted Mabrey, que trabaja en Palantir, cuenta el origen con una comparación de su director. En un buen restaurante francés, el mozo es parte de la cocina: conoce los platos por dentro y, si elegís mal el vino, te lo dice. El FDE sería ese mozo. Es una linda imagen. También es la versión de la empresa. El propio Mabrey cuenta que durante mucho tiempo los criticaron por trabajar así, y sostiene que la crítica estaba equivocada. Más abajo la miramos con otras fuentes.

## Por qué volvió con los modelos de lenguaje

Hay otra manera de vender software: un producto igual para todos, que el cliente configura solo. Al lado de eso, el FDE parece una rareza cara. Entre 2025 y 2026, sin embargo, el nombre empezó a aparecer en muchos avisos.

Hay datos de ese crecimiento, con sus límites. Fortune publicó en septiembre de 2026, con números de Lightcast, que los avisos que piden FDE crecieron más de 1000 % entre enero y agosto frente a los mismos meses de 2025. En ese período el total de avisos de tecnología creció 13 %. Un porcentaje así puede salir de una base chica. Además cuenta avisos publicados: no dice cuánta gente consiguió trabajo ni cuántos puestos ya existían con otro nombre.

¿Por qué ahora? Las explicaciones que encontramos coinciden en tres puntos. Son argumentos de gente del rubro, no mediciones.

**Un modelo de lenguaje sirve para casi cualquier cosa y por eso no resuelve ninguna solo.** Un programa de facturación ya trae decidido qué es una factura. Un **LLM** (modelo de lenguaje de gran tamaño) recibe texto y devuelve texto. Alguien tiene que decidir qué datos ve, qué puede hacer con ellos y cómo se sabe si contestó bien. El fundador de Serval, que está armando un equipo de FDE, lo dice así en First Round: el límite dejó de ser lo que el software puede hacer y pasó a ser que alguien lo oriente hacia una tarea.

**La distancia entre la demo y el uso es más grande que antes.** Un asistente que contesta bien tres preguntas preparadas convence a una mesa entera. Con los mensajes de un lunes, mal escritos y con datos viejos, es otra historia. Esa distancia se recorre con el cliente, porque los casos difíciles los tiene él.

**Las empresas grandes compran con sus reglas.** Permisos, auditorías, datos que no pueden salir de un servidor. Un producto que no pasa por ahí no se usa, por bueno que sea.

Las empresas de modelos armaron sus propios equipos. El de OpenAI, según Orosz, empezó a principios de 2025 con dos personas y en agosto de ese año tenía más de diez. En los avisos que leímos el 23 de diciembre de 2026, OpenAI pide hacerse cargo desde el primer relevamiento hasta la puesta en producción, y mide el éxito por la adopción y el efecto en el trabajo del cliente. Anthropic pide construir aplicaciones dentro de los sistemas de los clientes y dejar por escrito los patrones que se repiten. Los avisos cambian: si los buscás hoy, pueden decir otra cosa.

> **Buen lugar para cortar.** Al volver, probá decir de memoria las cuatro partes de la definición. Lo que sigue muestra el trabajo de cerca.

## En qué se van las horas

**Caso ficticio.** Después de tres semanas con la empresa de heladeras, Renata revisa en qué se le fueron las últimas 40 horas:

- **13 horas de programar.** Un programa corto que compara comercios anotados dos veces, y una pantalla fea que dice qué repuesto podría hacer falta en cada visita de mañana.
- **11 horas al lado de alguien que trabaja.** Casi todas con Miriam, la coordinadora, que recibe los pedidos y decide qué técnico va a cada lugar. Miriam atiende el teléfono, mira la agenda y le pregunta a un técnico por radio si le quedan burletes. La agenda no tiene dónde anotar los burletes. Renata lo escribe en su cuaderno sin proponer nada.
- **7 horas para conseguir un permiso.** Iván, el encargado de sistemas, quiso saber quién más iba a ver el historial de visitas y pidió la respuesta por escrito. Tiene razón.
- **5 horas de mostrar y corregir.** Miriam encontró tres errores en cinco minutos. Dos eran del programa. El tercero era una regla que nadie había contado: a las carnicerías no se va los viernes.
- **4 horas de escribir y hablar con su propia empresa.** Gustavo, de producto, se enteró de que hay un segundo cliente que necesita anotar repuestos en la agenda.

Dos tercios del tiempo no fueron de programar. El reparto es inventado y se parece a lo que cuentan las fuentes, con diferencias grandes entre ellas. En 2019, en el blog de Palantir, un empleado contaba que pasaba un par de días por semana en lo del cliente, entre reuniones, vigilar lo que ya funcionaba, corregir y desplegar. Otra persona aclaraba que lo suyo cambiaba de un mes a otro. Nabeel Qureshi, que trabajó ahí ocho años y se declara optimista sobre la empresa, habla de tres o cuatro días por semana. En los avisos, los viajes van de un 25 % del tiempo en Palantir y Anthropic a un máximo de 50 % en OpenAI.

Orosz divide el trabajo de OpenAI en tres momentos: entender el problema, con unos días en lo del cliente; acordar con sus usuarios cómo se va a juzgar si anda; y entregar. En ese orden, el criterio de éxito aparece antes que el producto terminado. Vas a volver a encontrarlo en todas las lecturas.

## Cinco trabajos que se parecen

En la misma mesa de Osvaldo se podrían sentar cinco personas distintas. Para diferenciarlas no alcanza con preguntar qué saben, porque se superponen. Conviene preguntar qué dejan hecho y ante quién responden.

| Rol | Qué deja hecho | De qué responde |
|---|---|---|
| Ingeniero de software de producto | Una función que usan todos los clientes | Que el producto sirva y se pueda mantener |
| Sales engineer | Una demostración y respuestas técnicas antes de la compra | Que el cliente compre sabiendo qué compra |
| Solutions architect | Un diseño de cómo encajan los sistemas, y consejo | Que el diseño sea posible y correcto |
| Consultor | Un diagnóstico, una recomendación o un sistema a pedido | Lo que diga el contrato con ese cliente |
| FDE | Software funcionando en lo del cliente | Que se use, y que el producto aprenda de eso |

La tabla separa lo que en la práctica se mezcla. En OpenAI, según Orosz, los solutions architects asesoran y rara vez escriben código en la infraestructura del cliente; en otras empresas hacen casi lo mismo que un FDE. En Ramp, los FDE a veces participan antes de la venta, que sería terreno del sales engineer. Y hay consultores que programan y se quedan años.

La diferencia más difícil es la última. Un consultor y un FDE pueden escribir el mismo programa para el mismo cliente. Cambia quién paga el esfuerzo de repetirlo. A una consultora, que el próximo cliente pida casi lo mismo le trae otro contrato. A una empresa de producto le conviene que la segunda vez cueste menos que la primera, porque vende licencias. Thomas Otter, que trabajó años en software para empresas, lo lleva al dinero: cuando las horas del FDE se facturan, su atención termina en el proyecto de ese cliente, y el producto queda en segundo plano.

> **Buen lugar para cortar.** Cuando vuelvas, pensá en un trabajo que conozcas y ubicalo en la tabla por lo que deja hecho, sin mirar el nombre del puesto.

## Qué cambia de una empresa a otra

El mismo título nombra puestos muy distintos. Vinoo Ganesh, que pasó por Palantir y hoy dirige una empresa que vende herramientas para esto, escribió en septiembre de 2026 que se usan las mismas dos palabras para trabajos sin relación entre sí. Kabir Sial, inversor y también ex-FDE de Palantir, separa dos en una columna de la revista CIO: el que construye producto con el cliente y el que pone a andar una plataforma en varias cuentas a la vez. Opina que a la mayoría de las empresas le conviene el segundo.

Estas son las cosas que más cambian el día a día:

- **Cuántos clientes.** Uno solo durante meses permite conocer el problema a fondo. Con cinco o diez por persona, que es lo que Sial describe para el segundo tipo, el trabajo se parece más a configurar y responder.
- **A quién reporta.** Si depende de ventas, el apuro es cerrar o renovar. Si depende de producto, es encontrar lo que se repite. Ganesh pone mucho peso en esto, y tiene lógica: alguien decide qué pasa cuando las dos cosas chocan.
- **Quién paga sus horas.** Si el cliente las paga aparte, tiene derecho a decidir en qué se usan.
- **Qué puede tocar.** Un FDE puede cambiar el producto central, armar módulos aparte o solo configurar. Con lo último, el nombre queda grande.
- **Qué pasa después de entregar.** En algunas empresas el FDE atiende las fallas. En otras pasa todo a soporte.

El aviso casi nunca contesta las cinco. Sirven como preguntas para una entrevista.

## La tensión: este cliente o todos

**Caso ficticio.** Al segundo mes, Osvaldo pide que la agenda calcule las comisiones de los técnicos. Es razonable, Renata lo podría programar en dos días y lo dejaría contento. Gustavo, de producto, pregunta cuántos otros clientes pagan comisiones con esa fórmula. Ninguno, que se sepa.

Acá aparece el conflicto propio del puesto. Si Renata dice siempre que sí, la empresa termina manteniendo un sistema distinto por cliente. Si dice siempre que no, deja de enterarse de lo que el producto no resuelve, que era para lo que la mandaron.

Las fuentes no se ponen de acuerdo sobre cuánto hay que resistir.

**Mabrey** defiende pasarse del alcance. Para él, un FDE tiene que querer meterse en los problemas de al lado, porque ahí aparece el valor que nadie había pedido. Dice también que algunos productos necesitaron entre diez y veinte versiones a medida antes de que se entendiera cuál era la forma común. Es la opinión de alguien de una empresa a la que ese camino le salió bien.

**Marty Cagan**, del Silicon Valley Product Group, que asesora a equipos de producto, mira el riesgo opuesto. Mandar ingenieros a los clientes es una gran manera de descubrir qué construir, siempre que se visiten varios para hacer un solo producto. Una empresa que solo tuviera FDE terminaría manteniendo miles de soluciones a medida. Palantir se salva, según él, porque otra parte de la empresa convierte lo aprendido en plataforma.

**Ramp**, según lo que le contó a Orosz, busca un punto medio: tomar el pedido de un cliente, encontrar la versión general y construir esa. El ejemplo que dan es una función de viáticos hecha para uno que después sirvió a otros.

Las tres posiciones se pueden ordenar si preguntás en qué momento está el producto. Al principio nadie sabe cuál es la forma común, y hacer cosas a medida es la manera de averiguarlo. Con el producto maduro, cada excepción se mantiene durante años. Esa manera de ordenarlas es nuestra.

En el caso, Renata no programa las comisiones. Le propone a Osvaldo una exportación con las visitas por técnico, que él puede llevar a la planilla con la que ya calcula. La exportación sí les sirve a otros. Osvaldo queda conforme a medias, y eso también es un resultado posible.

> **Buen lugar para cortar.** Al volver, tratá de decir qué le contestarías a Osvaldo si insistiera con las comisiones.

## Las críticas, en serio

**«Es consultoría con otro nombre.»** A veces es cierto, y se puede comprobar. Ganesh propone fijarse en si lo aprendido vuelve a la empresa: si cada proyecto termina en el cliente y nadie cambia el producto, hay un equipo de servicios con un título más vistoso. La consultoría es un trabajo legítimo. El problema aparece cuando la empresa les dice a sus inversores, a sus empleados o a sí misma que está haciendo producto.

Orosz agregó a su artículo, en 2026, una observación que baja las expectativas: en la práctica, la mayoría de los FDE no parece aportar a la plataforma. Describe el puesto real como una mezcla de solutions architect de IA e ingeniero de producto. La cuarta parte de nuestra definición, entonces, es lo que el modelo promete, y conviene preguntar por ella en vez de darla por hecha.

**«No escala.»** Marc Andrusko, de la firma de inversión a16z, escribió en enero de 2026 sobre las startups que copian a Palantir. Advierte que muchas van a quedar como consultoras de un rubro, con márgenes de consultora. Recomienda despliegues con fecha de fin y mirar si el esfuerzo por cliente baja con el tiempo. A favor de Palantir, Qureshi recuerda que en 2023 su margen bruto rondaba el 80 % contra un 32 % de Accenture, lo que para él muestra que dejó de ser una empresa de servicios. Los dos argumentos conviven: que una lo haya logrado no dice cuántas lo intentaron y quedaron en el camino.

**«Deja al cliente dependiendo de una persona.»** Esta la agregamos nosotros. Un sistema hecho a medida por alguien brillante que después se va es una deuda para quien lo recibe. Ganesh cuenta de un arreglo provisorio suyo, un archivo con su propio nombre, que un año después seguía en uso. Buena parte de este atajo trata de que eso no pase: runbooks (guías para resolver una falla conocida), entrega, gente del cliente que pueda seguir sola.

**«Quema a la gente.»** Hay viajes, dos equipos con intereses distintos y poca separación entre semana y fin de semana cuando algo falla. No encontramos datos buenos sobre rotación o desgaste en este puesto. Si te interesa el trabajo, preguntalo.

## Cómo usar todo esto

Con lo anterior ya podés mirar un puesto o un proyecto y ubicarlo. Proponemos cuatro preguntas, en este orden:

1. **¿Quién escribe el código que el cliente usa?** Si nadie de este equipo lo hace, es asesoramiento o venta.
2. **¿Qué pasa el día después de entregar?** Quién atiende si falla, y durante cuánto tiempo.
3. **¿Qué cambió en el producto por el último cliente?** Pedí un ejemplo con nombre. «Compartimos aprendizajes» no es uno.
4. **¿El segundo cliente parecido costó menos que el primero?** Si nadie lo sabe, todavía no hay manera de decir si es producto o servicio.

Ninguna respuesta vuelve malo a un puesto. Te dicen en qué vas a pasar los días.

Volvamos a Osvaldo y su «IA que optimice las rutas». Antes de discutir qué rol hace falta hay una duda más urgente: si el problema son las rutas. De eso trata la lectura sobre entender el pedido. La primera práctica del atajo, la mañana en la oficina de la sodería, te hace mirar lo mismo con datos que no son de Renata.

## Para seguir leyendo

Los enlaces están en las fuentes del atajo, con estos títulos.

- **«What are Forward Deployed Engineers, and why are they so in demand?»**, Gergely Orosz, agosto de 2025. Es la mejor entrada: entrevistas con varias empresas, y la actualización de 2026 le discute a su propio artículo.
- **«Sorry, that isn’t an FDE»**, Ted Mabrey, septiembre de 2024. La defensa del modelo desde Palantir. Leelo buscando qué costos admite y cómo los justifica.
- **«Forward Deployed Engineers»**, Marty Cagan, septiembre de 2025. Corto y en contra de confundir producto con soluciones a medida. Conviene leerlo justo después del anterior.
- **«How to Become a Forward Deployed Engineer in 2027»**, Shubh Jain. Un cuaderno de trabajo con ejercicios para prepararse para el puesto. Tiene otro orden y otro propósito que este atajo.
