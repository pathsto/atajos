# Qué le falta a un sistema terminado

Esta lectura trata de lo que hace falta para que un sistema se use de verdad y siga andando después: qué puede tocar, qué datos ve, cómo se larga de a poco, cómo se sabe que falló y quién se queda con él. Al terminar vas a poder mirar un sistema listo para entregar y señalar qué le falta.

**Tiempo:** unos 17 minutos de lectura. Las seis preguntas llevan entre 10 y 15 más. Son estimaciones, sin medir. Hay tres lugares marcados para cortar. Si una pregunta no te sale, volvé a la sección, cerrala y probá de nuevo antes de mirar la respuesta.

**Caso ficticio.** Renata, la FDE, tiene lista la herramienta que sugiere qué repuestos cargar para las visitas de mañana, en una empresa que mantiene heladeras de comercios. Los números son inventados.

## Quién es el programa

Iván, el encargado de sistemas, pregunta con qué usuario se va a conectar la herramienta. Lo más rápido sería usar el de Miriam, que ya tiene todo habilitado. Renata dice que no, y las razones ordenan todo el tema.

Si el programa entra como Miriam, puede hacer todo lo que ella puede, incluso borrar una visita. En el historial no se distingue qué hizo ella y qué hizo el programa. Y si alguien cambia esa contraseña, la herramienta se apaga sin aviso.

El programa necesita su propia identidad y solo los permisos que usa: leer la agenda y agregar notas, como se acordó al empezar. Se conoce como **mínimo privilegio**. Vale para cualquier sistema, y pesa más cuando adentro hay un modelo de lenguaje, porque no podés prever todo lo que va a pedir.

OWASP, una fundación que publica guías de seguridad abiertas, le dice **agencia excesiva** a darle de más, y separa tres formas:

- **Funciones de más.** Le diste una herramienta que lee y escribe cuando solo hacía falta leer.
- **Permisos de más.** La función es la correcta y la cuenta con la que se conecta puede entrar a otras áreas.
- **Autonomía de más.** Ejecuta sin que nadie confirme algo que debería confirmarse.

Revisarlas por separado sirve porque se corrigen en lugares distintos. La primera se arregla en el código. La segunda la arregla Iván. La tercera se discute con Osvaldo, el gerente.

OWASP también recomienda que el control lo haga el sistema de destino. Escribirle al modelo «no modifiques visitas» orienta su conducta. Que la cuenta no pueda modificar visitas lo impide, aunque el modelo se equivoque. La lección sobre permisos y revisión de seguridad te deja buscar estos errores en un caso.

## Datos de personas

Los pedidos tienen nombres, direcciones y a veces el teléfono personal del encargado del comercio. Son **datos personales**: hablan de alguien que se puede identificar. La ley argentina incluye además los datos de empresas, así que el nombre de un comercio también cuenta.

Lo que sigue explica ideas para trabajar con cuidado. No es asesoramiento legal: en un proyecto real, preguntá a quien se ocupe de lo legal en las dos empresas. Usamos dos leyes de ejemplo. Si el cliente o las personas están en otro país, hay que mirar las de ahí.

La idea más útil es la **minimización**: usar solo lo que hace falta para el fin que se declaró. La ley argentina 25.326 pide que los datos sean adecuados, pertinentes y no excesivos (artículo 4). El reglamento europeo, el RGPD, tiene un principio equivalente (artículo 5). Para adivinar un repuesto hacen falta el modelo del equipo y la descripción de la falla. El nombre del encargado, no.

Sacar el nombre y dejar un número de cliente ayuda, y tiene un límite. Con otra tabla se puede volver a saber quién es. Eso se llama **seudonimizar**, y según el RGPD esos datos siguen siendo personales para quien puede volver a vincularlos. Tampoco alcanza con borrar una columna: en el texto libre alguien pudo escribir «preguntar por Marta, vive arriba del local».

La segunda idea es que **los datos no son tuyos para usarlos en otra cosa**. La empresa de Renata los trata por encargo del cliente. En Argentina, el artículo 25 dice que quien trata datos por cuenta de otro no puede usarlos para un fin distinto del que figura en el contrato, ni cederlos a otros, ni siquiera para guardarlos, y que al terminar tiene que destruirlos salvo autorización expresa. En Europa, quien hace ese trabajo solo sigue instrucciones documentadas del responsable (artículo 28). Entonces, «llevarse unos pedidos para mejorar el producto» no lo decide Renata, por buena que sea la idea.

Un modelo ajeno agrega un tercero. Mandarle el texto de un pedido es pasarle datos a otra empresa, muchas veces en otro país. Puede ser un impedimento: la ley argentina prohíbe, con excepciones, transferir datos a países sin protección adecuada (artículo 12). Por eso sumar un proveedor de modelo se consulta y se acuerda con el cliente antes de mandar el primer pedido. Las preguntas concretas son qué se envía, dónde se procesa, cuánto tiempo se guarda y si se usa para entrenar. La respuesta cambia según el proveedor y el contrato, así que se busca ahí, con fecha.

## Cuando el texto trae órdenes

Un modelo recibe las instrucciones de Renata y el pedido del comercio como un solo texto. Si el pedido contiene algo escrito como una orden, el modelo puede obedecerlo. Se llama **prompt injection**, inyección de instrucciones.

La comparación habitual es con la inyección SQL, un ataque viejo a las bases de datos que se resuelve separando las órdenes de los datos. El centro de ciberseguridad británico, NCSC, publicó un artículo que desaconseja esa comparación. En una base de datos la separación existe y se puede hacer cumplir. En un modelo de lenguaje no hay tal frontera: todo es texto del que se predice lo que sigue. Por eso el autor sostiene que quizás nunca se resuelva del todo, y que si un sistema no puede tolerar el riesgo que queda, tal vez no sea un buen uso para un modelo.

Cambia la pregunta de diseño. En vez de «¿cómo hago para que nunca le crea a un texto ajeno?», conviene «**si le cree, ¿qué puede pasar?**».

Hay filtros que detectan intentos y maneras de marcar qué parte es dato. Bajan la frecuencia y vale la pena usarlos. No se pueden presentar como una garantía. Lo que pone un techo al daño está afuera del modelo:

- **Bajar los permisos al leer texto ajeno.** El artículo del NCSC recoge una regla fácil de recordar: mientras el modelo procesa algo de una persona, que tenga los permisos de esa persona. Un comercio no puede ver el historial de otro; entonces el modelo, al leer su pedido, tampoco.
- **Cortar el camino hacia la acción.** Un trabajo de 2025 de varios investigadores propone un principio: una vez que el sistema leyó texto en el que no confía, ese texto no tiene que poder provocar ninguna acción con consecuencias.
- **Validar la salida con código.** Si solo se aceptan repuestos del catálogo compatible, cualquier otra respuesta se descarta, venga de un error o de una mala intención.

Mirá cómo queda la herramienta de Renata. El modelo lee pedidos escritos por desconocidos. No tiene herramientas, no ve otros clientes y su respuesta solo puede ser un orden dentro de una lista cerrada. En el peor caso, alguien logra que una camioneta lleve un repuesto inútil. Se entiende, se tolera y se puede escribir en una revisión de seguridad.

> **Buen lugar para cortar.** Al volver, pensá qué cambiaría en el peor caso si la herramienta además pudiera mandarles mensajes a los comercios.

## Largar de a poco

Hasta acá la herramienta anduvo en pruebas. Ahora la va a usar gente apurada con pedidos nuevos. El **despliegue gradual** consiste en exponer primero una parte, mirar y recién después ampliar.

En los servicios grandes se hace con un **canario** (*canary*): se manda la versión nueva a una porción del tráfico durante un tiempo. El libro de Google sobre confiabilidad da la cuenta que lo justifica. Si la versión nueva falla en el 20 % de los casos y la recibe el 5 % del tráfico, falla el 1 % del total. El mismo texto pone la condición: la porción tiene que ser representativa y durar lo suficiente.

Esa condición es la que no se cumple en lo de un cliente chico. En nuestro caso hay 24 pedidos por día. Un canario de 10 % recibiría unos dos. Si hubiera una falla grave en el 2 % de los casos, para tener un 95 % de probabilidad de verla al menos una vez harían falta 149 casos. A ese ritmo son 62 días hábiles, unos tres meses.

Con pocos casos conviene otra escalera:

1. **En *shadow mode*, a la sombra de lo que ya se hace.** La herramienta corre sobre todos los pedidos y nadie usa lo que dice. Se compara con lo que pasó. Los mismos 149 casos se juntan en algo más de seis días hábiles, sin que nadie trabaje con una sugerencia equivocada. No muestra cómo reacciona la gente al usarla. Lo practicás en «Probarlo al lado del trabajo real».
2. **Con una persona que decide.** Miriam ve la sugerencia y la acepta o la cambia. Muestra si sirve.
3. **Con parte del equipo.** Los técnicos de una zona durante dos semanas. Se elige una zona parecida al resto; la del técnico más entusiasta daría un resultado lindo y poco útil.
4. **Con todos.**

Cada escalón necesita tres cosas escritas antes de subir: qué se mira, qué valor hace volver atrás y quién lo decide. También hay que haber probado la vuelta. Un botón de apagado que nadie apretó es una suposición.

GOV.UK sigue una idea parecida para los servicios públicos. En la etapa que llama beta abre primero a un grupo chico, y pide mantener lo anterior funcionando mientras tanto. Tener la planilla vieja a mano una semana más parece desprolijo y es lo que permite volver.

## La persona que aprueba

Mucho de lo anterior descansa en que Miriam mire. ¿Cuánto se puede confiar en eso?

Menos de lo que parece. Una revisión de 74 estudios publicada en 2012 en una revista de informática médica trata el **sesgo de automatización**: la tendencia a apoyarse de más en lo que propone un sistema. Entre los factores que influyen nombra la carga de trabajo y la falta de tiempo. Ben Green revisó 41 políticas que exigían supervisión humana sobre algoritmos del Estado y concluyó que las personas no logran hacer ese control como se espera. Agrega algo incómodo: esas políticas pueden dar una seguridad falsa y permitir que proveedores y organismos eludan su responsabilidad. De los dos trabajos leímos solo el resumen.

De ahí no sale que haya que sacar a Miriam. Lo que sigue es propuesta nuestra para diseñar su revisión:

- Que la sugerencia diga **en qué se basa**. «Burlete: el pedido dice que gotea y se cambió hace tres años» se puede discutir. La razón la arma el código, con palabras copiadas del pedido y la fecha del historial, así el modelo sigue sin escribir texto libre. A nuestro juicio, «Burlete, 87 %» solo no alcanza para discutirla. La revisión de 2012 nombra los niveles de confianza actualizados entre lo que puede reducir el sesgo, así que mostrarlos además de la razón puede ayudar.
- Que rechazar sea tan fácil como aceptar.
- Que no tenga que mirar 24 iguales. Las dudosas van primero.
- Que se mida. Si acepta el 100 %, o la herramienta es perfecta o dejó de mirar. Se puede averiguar repasando con ella unas cuantas de la semana pasada.

La persona tampoco reemplaza lo que puede hacer el código. Lo que tiene respuesta exacta se verifica solo. A Miriam le queda lo que requiere saber del oficio.

## Enterarse antes que el cliente

El catálogo de repuestos se actualizó y nadie avisó. Desde esa mañana las sugerencias no tienen sentido. No hay errores en ningún lado: la herramienta contesta rápido y con el formato correcto. ¿Cómo se entera Renata?

**Observabilidad** es poder contestar preguntas sobre un sistema mirándolo desde afuera, incluso preguntas que no previste. La documentación de OpenTelemetry, un proyecto abierto, describe tres tipos de señales. Las **métricas** son números en el tiempo, como cuántas sugerencias se aceptaron hoy. Los **logs** son registros de cosas que pasaron. Las **trazas** siguen un caso por todos los pasos. En este caso, la métrica avisa que algo cambió, la traza muestra en qué paso y el log dice qué recibió.

Para que la métrica avise hay que haberla elegido bien. El libro de Google separa **síntoma** y **causa**. El síntoma es lo que sufre quien usa el sistema; la causa, lo que lo provoca. Para despertar a alguien sirven los síntomas. «El servidor usa 80 % de memoria» puede no importarle a nadie. «A las siete no estaba la lista» le importa a Miriam. El mismo capítulo advierte que cuando los avisos son demasiados la gente deja de leerlos.

En sistemas con modelos hay una falla propia: la respuesta impecable y equivocada. No la detecta un control técnico. Para verla hacen falta señales del trabajo: cuántas sugerencias cambia Miriam, cuántas veces el repuesto cargado volvió sin usar.

Hay un conflicto que cada proyecto tiene que resolver. El NCSC aconseja registrar bastante, quizás la entrada y la salida completas, para poder detectar abusos. La guía de OWASP sobre logs aconseja no dejar datos personales ahí, o enmascararlos. Las dos tienen razón, porque cuidan cosas distintas. **Proponemos** separar: un registro de uso diario, con identificadores, tiempos y resultado, que ve el equipo; y el texto completo aparte, por pocos días, con acceso de dos personas y un motivo anotado cada vez que se abre.

> **Buen lugar para cortar.** Al volver, decí con tus palabras qué diferencia hay entre un síntoma y una causa, con un ejemplo que no sea de computación.

## Cuánto cuesta de verdad

Cuando se habla del costo de un sistema con IA se suele mirar el precio del modelo. Hagamos la cuenta del caso, con precios inventados.

Son 480 pedidos por mes, tres llamadas al modelo por pedido y un centavo de dólar por llamada. Total: 14,40 dólares por mes.

Miriam tarda dos minutos en revisar cada sugerencia: 16 horas por mes. Mantener la herramienta, entre actualizar el catálogo y mirar fallas, lleva unas 6 horas. Son 22 horas de personas.

Del otro lado, evitar la mitad de las segundas visitas por falta de repuesto ahorraría 40 horas y media. Quedan 18 y media a favor. Si se evitaran solo 15 visitas de una hora y media, serían 22 horas y media: apenas empata. De ahí sale el umbral que Renata le dio a Osvaldo antes de empezar.

Con otros números el resultado cambia. Estas tres preguntas sirven igual.

En este caso el modelo es la parte barata y las personas, la cara. Bajar la revisión de dos minutos a uno rinde 8 horas por mes. Cambiar a un modelo que cueste la mitad rinde 7 dólares. Con millones de casos se puede dar vuelta. ¿Cuál es la parte cara en el tuyo?

Las horas no son intercambiables. Las 40 que se ahorran son de los técnicos y las 16 que se gastan son de Miriam. En la planilla queda un saldo a favor. Para ella es trabajo nuevo. ¿Quién gana y quién pone las horas?

El costo que más crece es el que no se ve al principio. En los libros de Google se llama *toil* al trabajo manual, repetitivo, que aumenta con el tamaño del servicio y no deja nada mejor que antes. Si cada repuesto nuevo obliga a tocar una lista a mano, esas 6 horas van a ser 12. ¿Qué parte crece cuando crece el uso?

> **Buen lugar para cortar.** Al volver, tratá de decir de dónde salen las 15 visitas del umbral.

## El papel para el peor día

Un **runbook** es un procedimiento escrito para una situación concreta: qué pasa, cómo se confirma, qué se hace, cómo se sabe que funcionó y a quién llamar si no. Lo va a leer alguien que no construyó el sistema, con el teléfono sonando.

Por eso fallan los que escribe quien más sabe: se saltea lo que le parece obvio. «Reiniciar el servicio» no dice cuál, desde dónde ni con qué cuenta. Amazon recomienda que otra persona lo pruebe siguiéndolo al pie de la letra. Así aparecen los huecos que uno solo no ve.

Hay dos ideas sobre qué escribir. Una quiere cubrir todas las fallas. La otra, pocas y con el primer paso siempre igual: volver a lo que funcionaba. Para un equipo chico preferimos la segunda. Si la lista de repuestos no salió, Miriam vuelve a preguntar por radio como hacía antes, y la investigación puede esperar al mediodía. Un procedimiento de una página que se entiende le gana a uno completo que nadie abre.

Después de una falla seria se escribe qué pasó y qué se va a cambiar. En Google lo hacen **sin buscar culpables**: suponen que cada uno actuó de forma razonable con lo que sabía. La razón es práctica. Si contar un error trae castigo, el próximo no se cuenta.

## Entregar

La entrega, *handover* en inglés, es el paso en que el sistema pasa a ser de otro. Se la confunde con una reunión y una carpeta. Cuando los equipos de confiabilidad de Google aceptan hacerse cargo de un servicio hacen una revisión previa, entrenan a quienes lo van a operar y pasan las responsabilidades de a poco, con el equipo que lo hizo todavía cerca. En lo de Iván hay una persona, no un equipo. La secuencia se puede copiar igual:

1. Renata opera e Iván mira.
2. Iván opera y Renata mira.
3. Iván opera solo una semana, con Renata disponible.
4. Renata pierde el acceso.

El segundo paso es el que se saltea cuando falta tiempo, y es donde aparecen las preguntas. El cuarto protege a los dos: mientras Renata conserve la llave, va a ser ella quien atienda. La guía de 18F, que era el equipo digital del gobierno de Estados Unidos, da otro criterio que se puede usar: que alguien de afuera lea la documentación y diga si explica el código.

Junto con el sistema se entregan las cosas que nadie nombra: quién paga la cuenta del modelo, cuándo vencen las claves, a quién se llama en la empresa del software, qué se decidió no hacer. La práctica sobre registros, caídas y costo te hace escribir una parte de esto para el asistente de la sodería.

## Dónde se discute todavía

**¿Quién debería operar lo que construyó un FDE?** Una posición dice que quien construye, opera, porque así aprende de las fallas. Otra, que un FDE atado a la operación de cinco clientes no puede ayudar al sexto. Las dos cierran si el pase tiene fecha. Lo que genera problemas es una situación común: nadie lo decidió y sigue contestando quien primero atendió el teléfono.

**¿Cuánta seguridad para un piloto?** Pedirle a una prueba de dos semanas los controles de un banco la mata antes de empezar. Dejarla sin ninguno crea una costumbre difícil de sacar, porque los pilotos que gustan se quedan. Un criterio posible: la formalidad puede esperar, el daño posible no. Un piloto puede no tener tablero de métricas. No puede tener una cuenta que borra visitas.

## Para seguir leyendo

- **«Prompt injection is not SQL injection (it may be worse)»**, NCSC, Reino Unido. Explica por qué la solución conocida no se puede trasladar. Lo firma una persona del organismo y tiene partes de opinión, bien marcadas.
- **«Canarying Releases»**, en *The Site Reliability Workbook*, Google. Los principios sirven siempre. Los volúmenes son de una empresa enorme, así que rehacé la cuenta con los tuyos.
- **«The Flaws of Policies Requiring Human Oversight of Government Algorithms»**, Ben Green, 2021. Incomoda a quien resuelve todo con «lo aprueba una persona».
- **«Observability primer»**, OpenTelemetry. Los conceptos de métricas, logs y trazas en una página, sin vender una herramienta.
