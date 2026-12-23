# Construir sobre sistemas que no son tuyos

Esta lectura trata de tres decisiones técnicas que aparecen en casi cualquier trabajo con un cliente: cómo unir datos que nadie pensó para unir, cómo repetir un proceso sin hacer daño y cuándo un modelo de lenguaje aporta algo. Al terminar vas a poder decir qué prueba haría falta antes de confiar en cada una.

**Tiempo:** unos 16 minutos de lectura. Las seis preguntas llevan entre 10 y 15 más. Son estimaciones, sin medir. Hay dos lugares marcados para cortar. Si una pregunta no te sale, volvé a la sección, cerrala y probá de nuevo antes de mirar la respuesta. No hace falta programar para seguirla; los términos se explican cuando aparecen.

**Caso ficticio.** Renata, la FDE, trabaja para un cliente que mantiene heladeras de comercios. Acordaron probar durante seis semanas una lista diaria: para cada visita de mañana, qué repuesto conviene cargar en la camioneta. La lista sugiere y Miriam, la coordinadora, decide. Los números son inventados.

## Los datos cuentan cómo se trabajaba

Renata necesita juntar tres lugares: la agenda, con las visitas; la planilla del depósito, con los repuestos que salieron; y el sistema contable, con lo facturado. Cada uno está bien para lo que se hizo. Los problemas aparecen en las uniones.

Para cada dato conviene saber cuál es la **fuente de verdad**: el sistema que manda cuando dos no coinciden. No hay un sistema que mande en todo. La agenda manda sobre el horario de la visita. La planilla del depósito, sobre qué repuesto salió. Si nadie lo decidió antes, lo va a decidir el código, según cuál lea último, y nadie se va a enterar.

Vinoo Ganesh escribe que buena parte del trabajo de un FDE es descubrir que una misma cosa tiene cuatro nombres en cuatro áreas. También pasa al revés. En nuestro caso, «equipo» es una heladera para los técnicos y una cuadrilla de personas para administración. Un campo con ese nombre se une sin errores y da cualquier cosa.

Los vacíos son peores que los errores. Ganesh cuenta que en un banco las fechas en blanco se convertían en el 1 de enero de 1970, el día cero de muchos sistemas. Nadie lo vio hasta que el programa intentó armar 2,3 millones de grupos por fecha y se cayó. Tuvieron suerte: una falla que explota se nota. La misma fecha falsa en un promedio habría dado un número creíble.

De ahí sale una regla general. **Un dato que falta tiene que seguir faltando** en cada paso, con su motivo si se conoce. Completarlo con cero, con hoy o con el último valor es una decisión, y tiene que tomarla alguien que sepa para qué se va a usar.

¿Conviene arreglar los datos en el origen o en el programa que los une? En el origen se arregla para todos y hay que convencer a gente que no te pidió nada. En el programa es rápido y la corrección queda escondida en un lugar que solo vos conocés. Para un piloto suele alcanzar lo segundo, con una condición: que cada corrección quede anotada y se pueda contar. Si la lista de correcciones crece todas las semanas, el problema está en el origen.

## ¿Son el mismo?

La agenda dice «Carnicería Ruta 5, Belgrano 1200». El sistema contable dice «R. 5 Carnes SRL, Belgrano 1202». Decidir si dos registros hablan de la misma cosa se llama **vinculación de registros**, en inglés *record linkage*.

Si los dos sistemas compartieran un identificador, se terminaba el problema. Como no lo comparten, hay dos caminos.

**Reglas.** «Misma calle, altura con diferencia menor a 10 y mismo modelo de heladera». Se entienden, se discuten con Miriam y fallan siempre igual. Se rompen con casos que no imaginaste.

**Probabilidades.** El modelo clásico, de Fellegi y Sunter, le da un peso a cada coincidencia. Splink, una biblioteca abierta del Ministerio de Justicia británico, lo explica con dos preguntas. Si los dos registros son de la misma cosa, ¿qué tan seguido coincide este campo? Eso habla de la calidad de los datos. Y si son de cosas distintas, ¿qué tan seguido coincide igual, por casualidad? Que coincida la ciudad dice poco. Que coincida un número de serie dice mucho.

Con pocos miles de registros y alguien que conozca a los clientes, las reglas y una revisión a mano suelen bastar. Las probabilidades ganan cuando hay demasiado para mirar o cuando ningún campo alcanza solo.

Los dos caminos se equivocan de dos maneras, y no cuestan lo mismo. **Unir de más** mezcla dos comercios: el técnico llega con el repuesto de otra heladera y el historial de un cliente aparece en el de otro. **Unir de menos** deja a un comercio partido en dos: se pierde parte de su historia. Bajar una suele subir la otra. Hay que elegir cuál duele más, y eso depende del uso. Para sugerir repuestos, un poco de historia perdida se tolera. Para facturar, ninguna de las dos.

Renata une 300 equipos con reglas. Revisa 50 elegidos al azar y encuentra 6 mal unidos, un 12 %. Si la muestra representara exactamente al total, habría unos 36. Con 50 casos no se puede ser tan preciso: el intervalo de 95 %, calculado con el método de Wilson, va de 6 % a 24 %. Son entre 17 y 71 equipos. Para decidir, alcanza. Hasta en el mejor caso son demasiados para usar esa unión sin que alguien la revise.

Fijate que revisar una muestra de las uniones hechas solo encuentra las que sobran. Para encontrar las que faltan hay que mirar los registros que quedaron solos. Es un olvido común, porque a esos nadie los está viendo.

> **Buen lugar para cortar.** Al volver, pensá en un dato que tengas en dos lugares, como un contacto en el teléfono y en el correo. ¿Cuál manda cuando no coinciden? Si programás, ahora podés hacer «Cada pedido con su respaldo» y volver.

## Hacerlo dos veces sin que se note

Cada mañana el programa de Renata escribe una nota en la agenda para cada visita. Un lunes manda la nota de la visita 212 y la agenda no contesta. ¿Se escribió?

No hay manera de saberlo desde ese lado. Que venza el **timeout**, el tiempo máximo de espera, no significa que la operación no se hizo. Pudo perderse el pedido o pudo perderse la respuesta. Si Renata no reintenta, quizás falte la nota. Si reintenta, quizás haya dos.

La salida es que repetir no cambie nada. Una operación es **idempotente** cuando hacerla varias veces deja lo mismo que hacerla una. La norma de HTTP lo define así para los métodos que piden guardar un contenido en un lugar determinado o borrarlo: «la nota de la visita 212 es esta» se puede repetir. «Agregá una nota» no.

Cuando la operación es de las que agregan, se le pone un identificador. Quien pide manda una clave, y quien recibe recuerda las que ya cumplió. Hay dos decisiones que parecen detalles:

**De dónde sale la clave.** Una idea tentadora es calcularla del contenido: si dos pedidos son iguales, es el mismo repetido. El equipo de Amazon que escribió sobre esto prefiere que la ponga quien hace el pedido, porque dos pedidos iguales pueden ser intencionales. Un comercio puede pedir dos burletes idénticos en el mismo día porque tiene dos heladeras.

**Cuándo se anota.** Guardar la clave y hacer el cambio tienen que ocurrir juntos, o no ocurrir. Si primero se hace el cambio y el programa se cae antes de guardar la clave, el reintento lo repite. Si es al revés, el reintento cree que ya estaba hecho y se pierde.

Las claves además vencen. En la documentación que leímos en diciembre de 2026, Stripe avisa que las de su primera versión se pueden borrar después de 24 horas. Un reintento a los tres días podría contar como nuevo. Buscá ese plazo en cualquier servicio que uses.

Reintentar también tiene un costo para el otro. Si un sistema está lento porque está saturado, recibir todo de nuevo lo hunde más. Amazon describe el caso extremo: cinco servicios encadenados que reintentan tres veces cada uno pueden multiplicar por 243 los pedidos que llegan al último. Aconsejan esperar cada vez más entre intentos, sumar una demora al azar para que no vuelvan todos juntos, y reintentar en un solo nivel. En lo de un cliente chico, el sistema que tirás abajo puede ser el que usan para atender el teléfono.

Hay una pregunta que los reintentos no resuelven: qué hacer si nunca contesta. Alguna vez hay que parar, dejar anotado qué quedó sin confirmar y avisarle a una persona. La práctica de repetir sin duplicar te hace programar la parte de las claves con los pedidos de la sodería.

## ¿Hace falta un modelo?

Renata tiene por fin una tabla con visitas, equipos y repuestos. Antes de llamar a un modelo prueba algo más simple: para cada modelo de heladera, sugerir los dos repuestos que más se usaron en el último año.

Zinkevich, de Google, abre sus reglas de aprendizaje automático con ese consejo: no tengas miedo de lanzar sin él. Anthropic dice algo parecido sobre los modelos de lenguaje: buscá la solución más simple y sumá complejidad cuando esté demostrado que mejora. Que lo diga una empresa que vende modelos le da algo de peso, aunque tampoco le cuesta mucho decirlo.

Zinkevich agrega el otro lado. Una regla simple está bien; cuando las reglas se vuelven una maraña de excepciones, un modelo entrenado es más fácil de mantener. Lo simple no gana siempre. Gana mientras siga siendo simple.

¿Dónde aporta un **LLM**, un modelo de lenguaje? Cuando la entrada es texto libre que varía más de lo que se puede listar y un error se puede detectar antes de que haga daño. Los pedidos dicen «hace un ruidito y después para», «no enfría de abajo», «gotea». La tabla de repuestos frecuentes ignora esas frases. Un modelo las puede leer.

¿Dónde no conviene? Donde hay una respuesta exacta que se puede calcular, como sumar existencias. Donde la misma entrada tiene que dar siempre la misma salida. Y donde nadie va a poder darse cuenta de que está mal.

La solución de Renata usa los dos. El código arma la lista de repuestos **compatibles** con ese modelo de heladera, porque eso está en un catálogo y no se adivina. El modelo lee el pedido y ordena esa lista. No puede proponer algo de afuera, porque el código descarta lo que no esté. La parte que puede fallar quedó chica y del lado donde Miriam la ve.

> **Buen lugar para cortar.** Al volver, contestá sin mirar: ¿qué parte de la sugerencia decide el código y cuál decide el modelo? ¿Qué se gana con separarlas? Si programás, ahora podés hacer las lecciones 3 y 4 y volver.

## Qué ve el modelo cuando contesta

Un modelo no conoce al cliente. Lo que sabe del caso es lo que recibe en ese momento, y a eso se le dice **contexto**: las instrucciones, los datos, los ejemplos y lo que ya se conversó. El **prompt** es la parte que escribís vos.

Con una respuesta mala conviene hacerse primero una pregunta: con lo que tenía adelante, ¿una persona del oficio podía contestar bien? Si no podía, falta información. Si podía, falla cómo la usa. La guía de precisión de OpenAI organiza sus consejos en esos dos ejes y aclara que no son una escalera que se sube en orden.

**Cuando falta información**, hay que hacérsela llegar. Si es poca y siempre la misma, va en el prompt. Si está repartida en muchos documentos, un buscador trae las partes que vienen al caso antes de cada respuesta. Se llama **RAG**, generación aumentada por recuperación. Si cambia todo el tiempo, como las existencias del depósito, se consulta en el momento con una **herramienta**, una función del sistema que el modelo puede pedir que se ejecute.

RAG agrega un lugar más donde fallar. El buscador puede traer el manual de otro modelo de heladera, y el modelo va a redactar una respuesta impecable con el dato equivocado. Por eso se evalúan por separado: primero si trajo lo que correspondía, después qué hizo con eso.

**Cuando falla el uso**, se empieza por las instrucciones y los ejemplos. Una instrucción útil es concreta y se puede comprobar. «Sé preciso» no dice nada. «Si el pedido no menciona ningún síntoma, devolvé la lista vacía» se puede verificar con diez casos.

El **fine-tuning** sigue entrenando el modelo con ejemplos propios. Ayuda a que tome una forma, un tono o un criterio difícil de describir. Para enseñarle datos es mala elección: un estudio de 2023 que comparó las dos cosas con preguntas de conocimiento encontró que RAG daba mejores resultados que seguir entrenando con esos textos. Los modelos cambiaron desde entonces y vale la pena volver a mirarlo. Hay además una razón que no depende de los modelos: un dato que cambia el jueves obligaría a entrenar de nuevo el viernes.

La lista de Renata usa poco de todo esto. En el prompt van las instrucciones, el texto del pedido y los repuestos compatibles, que caben enteros. El código consulta las existencias en el momento y no hace falta un buscador. Tampoco entrena nada.

**¿Y poner todo en el contexto, por las dudas?** Las ventanas crecieron y la tentación es grande. Un trabajo de 2023, conocido como *Lost in the Middle*, mostró que los modelos de esa época aprovechaban peor lo que quedaba en el medio de un texto largo. Anthropic, en su guía de 2025 sobre contexto, sostiene que la precisión sigue bajando a medida que crece y recomienda buscar el conjunto más chico que alcance. Cuánto baja en tu caso se averigua probando. Mandar de más tiene otros dos costos que no dependen del modelo: se paga por cantidad de texto, y viajan datos del cliente que no hacían falta.

## Cómo sabés que funciona

Un modelo puede dar respuestas distintas a la misma pregunta, y un cambio en el prompt que arregla un caso puede romper otros tres. Mirar algunas respuestas y decir «anda bien» no alcanza. Una **eval** es una prueba repetible: un conjunto de casos, una manera de decidir si cada resultado sirve y un registro para comparar versiones.

**De dónde salen los casos.** De la realidad, y sobre todo de lo que falló. Anthropic sugiere empezar con entre 20 y 50. Renata toma 50 pedidos viejos en los que se sabe qué repuesto hizo falta. Agrega aparte otros 20 en los que no hizo falta ninguno. Sin esos, un sistema que siempre sugiere algo parecería muy bueno.

**Contra qué se compara.** El número solo no dice nada. En los 50 pedidos, el repuesto correcto aparece entre los dos primeros así:

| Método | Aciertos en 50 | Listas vacías en los 20 que no necesitaban nada |
|---|---|---|
| Repuestos más usados, sin modelo | 24 | 0 |
| Modelo con el texto del pedido | 33 | 14 |
| Un técnico con experiencia, leyendo lo mismo | 35 | 16 |

El 33 parecía bajo hasta que apareció la última fila. Con lo que dice el pedido, ni quien conoce el oficio acierta siempre. Es una pista de que para subir quizás haga falta otra información, como una foto. No es un techo demostrado: un solo técnico pudo pasar algo por alto. La última columna muestra lo que los 50 escondían: la regla simple nunca se queda callada, y en los 20 carga repuestos de más.

**Quién decide si está bien.** Cuando hay una respuesta conocida, el código compara. Cuando es un texto, lo juzga una persona, que cuesta tiempo, u otro modelo, que es barato y tiene sus manías. Un estudio de 2023 encontró que un modelo como juez coincidía con las personas más del 80 % de las veces, y también que tendía a preferir la respuesta que aparecía primero, la más larga y la escrita por él mismo. Se puede usar si antes lo comparaste con personas en tus propios casos. Hamel Husain, que asesora a equipos en esto, insiste en algo menos vistoso: leer los datos, siempre, también cuando los números dan bien.

**Qué error importa.** Un repuesto de más en la camioneta ocupa lugar. Decirle a Miriam que un repuesto es compatible cuando no lo es puede arruinar un equipo. Contarlos juntos en un promedio esconde el segundo. Van en renglones separados y con exigencias distintas: el primero puede fallar bastante, el segundo tiene que dar cero.

**Qué dice un cero.** Supongamos que en 50 casos no hubo ningún error grave. Si el sistema fallara gravemente en 6 de cada 100, la probabilidad de no ver ninguno en 50 sería 0,94 multiplicado por sí mismo 50 veces: 4,5 %. O sea que una falla de ese tamaño ya es difícil de creer, y una de 2 % sigue siendo muy posible. El cero de la prueba no es un cero en la realidad. Por eso lo grave se frena además con código, como el filtro de compatibles, y con una persona que mira.

La práctica sobre la eval del asistente de la sodería tiene un caso en el que el promedio sube y la versión no debería salir. Vas a llegar con ventaja.

## Dónde se discute todavía

**¿Primero la eval o primero el producto?** Anthropic recomienda escribirla temprano, porque obliga a definir qué es acertar. Husain pone el acento en otro lado: advierte contra las evaluaciones genéricas y arma las suyas con fallas que vio en los registros de uso. Se pueden combinar: diez casos obvios antes de empezar, y el resto a medida que aparecen fallas. La combinación es propuesta nuestra.

**¿Cuánto se deja en manos del modelo?** Un **agente** decide solo qué pasos seguir. Un **flujo** (*workflow*) tiene los pasos escritos en el código y usa el modelo en algunos. El agente se adapta a lo inesperado y es más difícil de probar, porque cada vez puede tomar otro camino. En lo de un cliente que recién empieza, preferimos el flujo: cuando falla se puede señalar en qué paso.

**¿Vale la pena construir algo así si el modelo del año que viene lo hace solo?** Puede ser que una parte del trabajo sobre prompts envejezca rápido. Las uniones de datos, las claves para no duplicar y los casos de prueba van a seguir sirviendo con cualquier modelo. Si el tiempo es poco, esa es la parte en la que conviene ponerlo.

Volvamos a la lista de Renata. Junta tres sistemas sin inventar lo que falta, se puede correr dos veces, usa el modelo solo donde hay texto que leer y tiene una prueba que muestra cuánto acierta frente a dos alternativas. Todavía no la usó nadie. La lectura que abre la etapa siguiente trata de lo que falta para que pueda usarse sin que haya que cruzar los dedos.

## Para seguir leyendo

- **«Making retries safe with idempotent APIs»**, Malcolm Featonby, Amazon Builders’ Library. Explica con cuidado por qué dos pedidos iguales pueden no ser el mismo. Es Amazon contando sus propias decisiones.
- **«The Fellegi-Sunter model»**, documentación de Splink. La parte matemática de unir registros, con ejemplos. Leela si las reglas te quedaron cortas.
- **«Rules of Machine Learning»**, Martin Zinkevich, Google. Es anterior a los modelos de lenguaje y buena parte sigue sirviendo. Las primeras cuatro reglas alcanzan para empezar.
- **«Your AI Product Needs Evals»**, Hamel Husain. Cómo se arma una eval a partir de errores reales, con un caso de un cliente suyo.
