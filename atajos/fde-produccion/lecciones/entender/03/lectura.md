# Renata todavía no construye nada

Esta lectura trata de lo que pasa antes de construir: entender qué necesita el cliente, medirlo, decidir qué entra y descubrir en qué te podés estar equivocando. Al terminar vas a poder explicar por qué cada una de esas cosas ahorra trabajo y en qué casos no alcanza.

**Tiempo:** unos 18 minutos de lectura. Las seis preguntas llevan entre 10 y 15 más. Son estimaciones, sin medir. Hay dos lugares marcados para cortar. Si una pregunta no te sale, volvé a la sección, cerrala y probá de nuevo antes de mirar la respuesta.

**Caso ficticio.** Seguimos a Renata, la FDE que una empresa de software de agenda mandó a trabajar con un cliente que mantiene heladeras de comercios. Osvaldo, el gerente de operaciones, pidió «una IA que optimice las rutas». Todos los números del caso son inventados y las cuentas se pueden rehacer con lo que está escrito.

## Un pedido es una hipótesis

Cuando alguien pide «una IA que optimice las rutas», en una frase vienen tres cosas pegadas: algo que le molesta, una explicación de por qué pasa y una solución. Osvaldo ve que los técnicos no llegan a todo. Supone que es porque manejan demasiado. De ahí sale que hay que ordenar mejor los recorridos.

La molestia casi siempre es verdadera. La explicación puede estar equivocada, y la solución depende de ella. Por eso conviene tratar el pedido como una **hipótesis**: una idea que se puede probar antes de invertir en ella.

La guía de servicios digitales del gobierno británico, GOV.UK, llama **discovery** a la etapa en que se hace esto. Pide que, si el equipo recibe una solución ya definida, la vuelva a escribir como un problema por resolver. Y aclara algo que se olvida rápido: terminar el discovery decidiendo no seguir es un buen resultado, porque evita gastar en algo que no hacía falta.

Esa guía está pensada para servicios públicos con equipos completos y calcula entre cuatro y ocho semanas. Un FDE suele tener días. Se achica el tiempo y el razonamiento queda igual.

**¿Por qué el cliente no dice directamente el problema?** Hay razones respetables. Pensó en el tema y te trae su conclusión para ahorrarte camino. Vio una solución parecida en otro lado. Tuvo que ponerle un nombre para conseguir presupuesto. Si contestás «ese no es tu problema», le estás diciendo que perdió el tiempo. Funciona mejor preguntar por el camino: «¿Qué viste que te hizo pensar en las rutas?».

Shape Up, el libro donde la empresa Basecamp cuenta cómo decide qué construir, trae un ejemplo parecido. Les pedían un calendario. En vez de preguntar cómo lo querían, preguntaron **cuándo** lo habían necesitado por última vez. La respuesta fue una situación concreta, bastante más chica que un calendario entero. El «cuándo» lleva a un hecho; el «cómo lo querés» lleva a imaginar una pantalla.

Hay una posición contraria que vale la pena escuchar. A veces el cliente sabe muy bien qué necesita y el discovery se vuelve una manera educada de no creerle. Si Iván, el encargado de sistemas, pide que una exportación salga en otro formato porque el sistema contable no lee el actual, el problema ya está demostrado: alcanza con ver el error una vez. **Cuánto investigar depende de lo que cuesta equivocarse**, y una exportación mal hecha se corrige en una tarde.

## Mirar, escuchar y medir dan cosas distintas

Renata tiene tres maneras de enterarse de cómo se trabaja. Fallan de formas diferentes, y por eso sirven juntas.

**Preguntar** da los motivos, la historia y lo que a la gente le preocupa. Falla porque las personas cuentan cómo debería ser el trabajo o cómo fue el peor día. Nadie miente: recordamos lo que se destaca.

**Observar** muestra lo que nadie cuenta porque le parece obvio. Miriam, la coordinadora, le pregunta por radio a un técnico qué repuestos lleva. Nunca lo mencionó en la reunión. Falla porque ves pocas horas, y porque la gente trabaja distinto cuando la miran.

**Mirar los registros** da la cantidad. Falla cuando el registro no guarda lo que importa, o cuando un mismo nombre quiere decir cosas distintas. «Cerrada», en la agenda de este cliente, puede ser que la heladera quedó andando o que el técnico se fue.

Vinoo Ganesh, que también pasó por Palantir, cuenta un caso de su trabajo que muestra el valor de estar ahí. En un cliente de una startup donde estuvo después, una persona de calidad de datos trababa el paso a un formato de archivos más rápido, y nadie entendía por qué. Se sentaron a mirarla: revisaba los archivos haciendo doble clic, y el formato nuevo no abría así. Le hicieron un visor esa noche y a los dos días aprobó el cambio. El proceso bajó de 17 horas a 2. Lo cuenta el propio Ganesh, así que tomalo como un buen ejemplo y no como prueba de que siempre salga.

Al terminar, Renata separa sus notas en tres: lo que vio, lo que midió y lo que le dijeron. Es la misma separación que hiciste con la mañana en la oficina de la sodería.

## Medir antes de prometer

La **línea de base** (en inglés, *baseline*) es la medida de cómo están las cosas antes de cambiar algo. Sin ella, dentro de tres meses cada uno va a recordar el pasado que le convenga.

Renata le pide a Iván un mes de historial. Son 20 días hábiles y 480 pedidos de reparación. En 96 hubo que volver una segunda vez. Son el 20 %, y en total se hicieron 576 visitas. Osvaldo no conocía el número. Miriam dijo que le parecía bajo.

Con el historial y dos tardes de revisar notas, clasifica por qué se volvió:

| Motivo de la segunda visita | Pedidos |
|---|---|
| Faltaba un repuesto | 54 |
| El diagnóstico cambió al abrir el equipo | 24 |
| El comercio estaba cerrado | 12 |
| No se sabe | 6 |
| **Total** | **96** |

Ahora puede comparar la idea de Osvaldo con otra. Hace una cuenta gruesa, con dos supuestos que anota: cada visita lleva 25 minutos de viaje y cada segunda visita ocupa 90 minutos en total.

- **Mejorar las rutas.** Son 576 visitas de 25 minutos: 240 horas de viaje por mes. Si el recorrido mejorara 10 %, se ganarían 24 horas.
- **Volver menos por repuestos.** Son 54 visitas de 90 minutos: 81 horas. Si se evitara la mitad, se ganarían 40 horas y media.

La cuenta no demuestra que las rutas estén bien. Dice que, con estos supuestos, hay otra cosa que rinde más, y muestra qué habría que creer para pensar lo contrario: que las rutas pueden mejorar 17 % o más. Si Osvaldo tiene razones para creerlo, la discusión pasa a ser sobre ese número, que se puede averiguar.

Fijate en los 6 pedidos con motivo desconocido. Renata los deja en la tabla. Repartirlos entre los otros motivos daría una tabla más prolija y taparía que el registro tiene un agujero.

> **Buen lugar para cortar.** Antes de volver, intentá reconstruir de dónde salen las 24 horas y las 40 y media. Si te falta un dato, buscalo arriba. Si programás, ahora podés hacer «Mirar los datos y escribir el número» y volver.

## Cuando te piden que prometas un número

Osvaldo ve la tabla y pregunta lo que preguntaría cualquiera: «¿Entonces cuánto baja?». Hay tres respuestas posibles y dos son malas.

«La mitad» es mala porque sale de la cuenta anterior, donde la mitad era un supuesto para comparar. En la próxima reunión va a ser una promesa.

«No se puede saber» es mala porque es verdad y no ayuda a decidir. Osvaldo tiene que justificar un gasto.

La tercera separa lo que depende de Renata de lo que no. Ella puede comprometerse a que la lista esté cada mañana antes de las siete, a que cada sugerencia diga en qué se basa y a medir el resultado de la misma forma que la línea de base. Que las segundas visitas bajen depende además de que el depósito tenga el repuesto, de que el técnico lo cargue y de que el pedido describa bien la falla. Sobre eso puede dar una condición: «Con menos de 15 visitas evitadas por mes, el sistema no paga lo que cuesta mantenerlo y yo recomendaría cortar».

Ese 15 no es un pronóstico. Es un **umbral de decisión**: el punto a partir del cual conviene seguir. Se calcula sin saber el futuro, porque depende de costos que ya se conocen. En la lectura sobre entregar y operar vas a ver de dónde sale. Acordarlo antes de empezar protege a los dos, porque después cualquiera se encariña con lo que construyó.

Puede que Osvaldo lo rechace: «Si escribo que con menos de 15 cortamos, el dueño no lo firma». No conviene borrar el umbral para que el proyecto salga. Renata puede preguntarle qué resultado le parecería poco a él, o proponer que en esa fecha se revise en vez de cortar, con el costo a la vista. Si tampoco acepta mirar el resultado en una fecha, eso también es información: hay que decidir si se empieza igual, y quien lo decide tiene que saber que no hay criterio para parar.

El estilo depende del cliente. Hay quien prefiere que le digan un número y se lo corrijan más tarde. Si te toca uno así, dalo con sus condiciones en la misma frase, y por escrito. Las condiciones que se dicen aparte se pierden en el primer reenvío.

## Un número que se puede cumplir haciendo trampa

Renata y Osvaldo acuerdan que el piloto va a mirar cuántos pedidos necesitan una segunda visita. Es una buena medida. También se puede mejorar sin arreglar ninguna heladera.

Un técnico podría cerrar el pedido y abrir otro nuevo para la segunda visita. Otro podría salir con la camioneta cargada con todos los repuestos del depósito. En los dos casos el número baja.

Se conoce como **ley de Goodhart**: cuando una medida se vuelve objetivo, deja de ser buena medida. David Manheim y Scott Garrabrant separan varias formas en que pasa. Nos sirven dos. En una, la gente cambia lo que hace para mover el número. En la otra nadie hace trampa: la medida acompañaba al resultado en condiciones normales y, al empujarla mucho, se separan.

La respuesta habitual es sumar **medidas de resguardo** (*guardrail metrics*), que muestran si el objetivo se está cumpliendo a costa de otra cosa. Para el caso:

- pedidos nuevos en el mismo comercio y equipo dentro de los siete días, que descubren la segunda visita disfrazada;
- repuestos que salen y vuelven sin usar, que descubren la camioneta cargada de más.

Las medidas de resguardo también tienen costo. Cada una hay que calcularla y alguien la tiene que mirar. Con dos o tres alcanza para un piloto. Si hacen falta diez, quizás el objetivo esté mal elegido.

Hay otra trampa, y no la pone nadie: el calendario. En verano las heladeras fallan más. Si Renata mide en los meses de calor y compara con los de frío, puede festejar una mejora que trajo el clima. Un **antes y después** se cree más cuando hay con qué comparar en las mismas fechas: otra zona que todavía no usa la herramienta, o los mismos meses del año pasado. Si no hay ninguna de las dos, se informa el cambio y se dice que no se sabe cuánto se debe a la herramienta.

## Scope: decidir qué queda afuera

El **scope** es el acuerdo sobre qué se va a hacer, qué no, y con qué condiciones. Mucha gente lo piensa como una lista de tareas. Sirve más como una decisión sobre qué riesgo tomar primero.

Hay dos maneras de armarlo:

- **Estimar.** Se define qué hay que hacer y se calcula cuánto lleva. El trabajo fija el tiempo.
- **Poner un límite.** Se decide cuánto tiempo merece el problema y se busca una versión que entre. El tiempo fija el trabajo. Shape Up le dice *appetite*, algo así como cuántas ganas hay de gastar en esto.

El libro defiende la segunda con un caso propio. Un cliente pedía reglas de permisos más complejas, un trabajo de unas seis semanas. Preguntando apareció lo que había pasado: alguien archivó un archivo sin saber que desaparecía para todos. Se resolvía en un día con una advertencia. Quien parte de cuánto merece gastar tiene motivos para seguir preguntando; quien solo estima, calcula las seis semanas.

El límite tiene su punto flojo. Basecamp decide sobre su propio producto, y si algo queda corto nadie le reclama. Con un cliente hay partes que no se achican: permisos, datos personales, el acuerdo de Iván para tocar el sistema. **Proponemos** usar las dos. Primero, listar lo que no se puede recortar y estimarlo. Con lo que queda del tiempo, decidir qué versión entra.

En el caso, el límite es de seis semanas. Lo que no se recorta: una cuenta que solo pueda leer la agenda y agregarle notas, sin modificar ni borrar visitas; que nadie fuera de la empresa vea nombres de comercios; y una forma de apagar todo. Eso se lleva dos semanas. En las otras cuatro entra una lista diaria: para cada visita de mañana, qué repuesto conviene cargar y en qué se basa. Queda afuera asignar visitas, tocar rutas y hacer pedidos al depósito.

Escribir lo que queda afuera incomoda, porque parece que uno se está atajando. Le sirve sobre todo al cliente: Osvaldo se entera hoy, y no en la semana seis, de que las rutas no se tocan. La lección sobre acordar el scope trabaja con una hoja de dos lados para escribirlo.

**¿Hay que defender el scope?** Las fuentes chocan. Ted Mabrey, de Palantir, escribe que un FDE desea que el alcance crezca, porque así se llega a los problemas importantes. Con fecha y presupuesto cerrados, la lógica es la opuesta. Las dos cosas pueden ser razonables según quién paga el cambio, y eso suele estar en el contrato: no es lo mismo cobrar por horas, por una suma fija o dentro de la licencia. Leelo antes de discutir. Si la empresa del FDE apuesta a una relación larga y absorbe el costo, crecer puede ser la estrategia. Si hay una fecha y un presupuesto cerrados, crecer sin sacar nada es prometer lo mismo con menos tiempo. Lo que no funciona en ningún caso es que crezca sin que nadie lo haya decidido.

> **Buen lugar para cortar.** Al volver, tratá de decir qué versión achicarías si las seis semanas fueran cuatro, y qué parte no se podría tocar.

## Cuatro personas, cuatro problemas

Un pedido entra por una persona y afecta a varias. Se les dice **stakeholders**: quienes deciden, usan, mantienen o sufren lo que se construye.

- **Osvaldo** quiere más visitas por día. Le tiene que mostrar algo al dueño en marzo.
- **Miriam** quiere que dejen de llamarla. Teme que la lista de repuestos sea el primer paso para reemplazarla.
- **Iván** quiere no quedarse con otro sistema que se rompe un sábado.
- **Pilar**, de administración, quiere que los repuestos usados coincidan con los facturados.

Ninguno está equivocado, y el sistema no puede poner a todos primero.

Una herramienta clásica es ubicar a cada persona según su influencia y su interés. La guía de métodos de 18F, el equipo de tecnología que tuvo el gobierno de Estados Unidos, la explica así y agrega una advertencia: ese mapa puede exponer a la gente. Un papel que dice «Miriam: poca influencia, en contra» es una falta de respeto y un problema si circula. Escribilo como si lo fuera a leer ella.

El mapa además ordena mal algo importante. La influencia para **aprobar** y la influencia para que algo **se use** son distintas. Osvaldo puede aprobar la herramienta en una reunión. Miriam puede dejarla morir sin decir una palabra, simplemente siguiendo como siempre.

Cuando los pedidos chocan, sirve buscar qué necesita cada uno por debajo de lo que pide. Osvaldo pide velocidad y necesita algo para mostrar en marzo. Miriam pide que no la reemplacen y necesita seguir decidiendo. Una lista que sugiere y deja que Miriam elija les sirve a los dos. A Pilar no le resuelve nada, y hay que decírselo.

A veces no hay una versión que concilie. Entonces decide quien responde por el resultado, no el que gana la discusión con el FDE. El trabajo de Renata es que esa persona elija viendo lo que pierde cada uno. Si Renata lo resuelve sola para evitar una reunión incómoda, se queda con una decisión que no le toca.

## Supuestos y riesgos: empezar por lo que puede hundir todo

Un **supuesto** es algo que das por cierto sin haberlo comprobado. Un **riesgo** es algo que puede salir mal. Están conectados: detrás de cada supuesto importante hay un riesgo que aparece si resulta falso.

Marty Cagan ordena los riesgos de un producto en cuatro preguntas: si a alguien le va a importar, si lo va a poder usar, si se puede construir y si le conviene al negocio. Trabajar en lo de un cliente agrega una quinta, que es nuestra: si te van a dejar. Qureshi, que trabajó ocho años en Palantir, cuenta que hubo pilotos enteros, de ocho a doce semanas, que se fueron en conseguir acceso a los datos. No fue un problema técnico. Alguien tenía que autorizar y no quería o no podía.

GOV.UK aconseja usar la etapa siguiente al discovery, que llama alpha, para probar primero los supuestos más riesgosos. Suena obvio y va contra la costumbre. Lo natural es empezar por lo que uno sabe hacer, porque da resultados rápido y tranquiliza a todos.

Renata escribe los suyos con la prueba más barata para cada uno:

| Supuesto | Si es falso | Prueba más barata |
|---|---|---|
| El pedido trae información suficiente para adivinar el repuesto | No hay nada para construir | Que un técnico con experiencia lo intente con 30 pedidos viejos, sin ver la solución |
| Los técnicos van a cargar lo que diga la lista | Se construye algo que nadie usa | Una lista hecha a mano durante tres días |
| El depósito tiene los repuestos comunes | La lista acierta y la camioneta sale vacía | Contar existencias de los diez más usados |
| Iván puede dar una cuenta que lea la agenda y agregue notas | No hay datos, o no hay dónde mostrar la lista | Pedirla el primer día |

La primera prueba no usa computadora. Si una persona que conoce el oficio no puede adivinar el repuesto con lo que dice el pedido, hay pocas razones para esperar que un modelo pueda. La segunda, tampoco: si con una lista hecha a mano los técnicos no cambian lo que cargan, el problema no es la lista.

Una prueba sirve cuando antes de hacerla escribiste qué resultado te haría cambiar de idea. Renata anota: «si el técnico acierta menos de 12 de 30, no seguimos por acá». El 12 es una decisión suya, discutible, y está tomada antes de mirar. Si lo eligiera después, siempre encontraría la manera de que diera bien.

## Dónde falla todo esto

El método tiene límites, y es mejor conocerlos.

**Medir lleva a preferir lo que se mide.** Las horas de viaje están en el sistema. El cansancio de Miriam, no. Una comparación en horas la deja afuera sin decirlo. Lo que no se puede contar se anota igual, con palabras.

**El discovery no termina nunca si nadie le pone fin.** Siempre queda una entrevista más. Un criterio que proponemos: parás cuando una respuesta nueva ya no cambiaría qué vas a construir primero.

**Estar cerca del cliente también sesga.** Después de un mes al lado de Miriam, Renata ve el mundo como Miriam. Adam Judelson, que también pasó por Palantir, recomienda hacer uno mismo el trabajo del usuario durante un tiempo y sostiene que esa etapa es una herramienta, no una forma de vida. Hay que volver a mirar desde afuera.

**A veces el pedido estaba bien.** Podría pasar que las rutas fueran el problema. Si después de medir da eso, el discovery no se desperdició: ahora hay un número para saber si la solución funciona.

Dos frases resumen el resultado de estas semanas. Las de Renata dicen: «De cada 100 pedidos, 20 necesitan otra visita, y en más de la mitad de esos faltaba un repuesto. Vamos a probar durante seis semanas si una lista de repuestos sugeridos los reduce, sin cambiar rutas ni quién asigna». La primera frase es el problema, y seguiría siendo cierta aunque nadie construyera nada. La segunda es la apuesta, con su plazo y su límite. En la lección optativa de las canchas vacías vas a escribir las dos por separado, con otro pedido y sin ayuda.

## Para seguir leyendo

- **«How the discovery phase works»**, GOV.UK Service Manual. Corta y concreta. Mirá en especial cuándo conviene no seguir.
- **«Set Boundaries»**, en *Shape Up*, de Ryan Singer. El capítulo del límite de tiempo y del pedido del calendario. Está escrito para una empresa de producto, así que preguntate qué cambia con un cliente adelante.
- **«Categorizing Variants of Goodhart’s Law»**, David Manheim y Scott Garrabrant, 2018. Un artículo breve sobre las formas en que un número deja de servir.
- **«The Pitfalls of Project Status Reporting»**, Mark Keil y otros, 2014. Es sobre informes que tapan problemas. La lectura de trabajar con el cliente vuelve a él.
