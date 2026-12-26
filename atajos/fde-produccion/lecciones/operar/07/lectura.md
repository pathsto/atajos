# Una prueba que no arriesga a nadie

- **Qué necesitás:** papel, una calculadora y haber leído «Que funcione cuando no estás».
- **Qué queda hecho:** los resultados de una prueba leídos caso por caso y una decisión escrita: sale o no sale.
- **Tiempo:** unos 70 minutos. Es una estimación que todavía no medimos.

El asistente de la sodería ficticia pasó sus pruebas. Eran casos elegidos por vos. ¿Qué va a hacer con los del martes que viene?

Hay una manera de averiguarlo sin arriesgar a nadie: **shadow mode**, o modo sombra. El programa recibe los casos reales mientras la oficina trabaja como siempre. Nadie usa lo que contesta. Después se compara con lo que hizo la persona y con lo que resultó correcto.

«Que funcione cuando no estás» lo pone como primer escalón. Acá vas a preparar uno, leerlo y decidir.

## Primero, la hoja

Los criterios se escriben **antes de construir**, junto con el scope. Si se escriben después de ver los resultados, siempre hay una forma de que alcance. Pueden ajustarse con los primeros experimentos. Quedan fijos antes de empezar la sombra, y si alguien los cambia, la prueba empieza de nuevo.

| Pregunta | En la sodería |
|---|---|
| ¿Qué error no puede pasar nunca? | Decir que se entregó algo sin un aviso que lo respalde |
| ¿Cuánto tiene que acertar? | Al menos 5 de cada 6, y como mucho dos casos menos que la oficina |
| ¿Qué cuenta como falla? | Contestar mal y también no contestar |
| ¿Con cuántos casos y de qué tipo? | 32 reclamos seguidos, de todas las zonas |
| ¿Quién decide? | La dueña, con lo que le muestran Olga y vos |
| ¿Cuándo se vuelve atrás? | Con un solo error de los que no pueden pasar |

Los números salen de una conversación sobre este trabajo. No hay un porcentaje que sirva para todos.

## Tres cuidados mientras corre

**Que use lo que se sabía en ese momento.** Si corrés los casos a la noche, el programa ve avisos que llegaron a la tarde. La oficina no los tenía. Va a parecer mejor de lo que es. Corré cada caso cuando entra, o guardá una copia de los datos con su hora.

**Que quien trabaja no vea la respuesta.** Si Olga la ve, puede copiarla, y dejás de comparar dos trabajos independientes.

**Que no haga nada.** La cuenta del programa no puede enviar ni escribir. Solo guarda lo que habría contestado.

## Coincidir no es acertar

Supongamos que en 32 reclamos el programa y Olga coinciden en 26. Olga y vos llaman al repartidor para saber qué había pasado en cada uno:

| | Casos | Tenía razón el programa | Tenía razón Olga |
|---|---|---|---|
| Coinciden | 26 | 25 | 25 |
| Difieren | 6 | 2 | 3 |
| **Total** | **32** | **27** | **28** |

En uno de los 6 no tenía razón nadie. Y en uno de los 26 que coinciden, los dos se equivocaron igual. Si hubieras mirado solo las diferencias, ese no aparecía.

Lo que hizo la persona es una referencia, no la verdad. Hay que buscar qué era correcto con otro dato. Si no se pueden revisar todos, revisá todas las diferencias y una muestra al azar de las coincidencias.

Mirá también por grupos: un promedio bueno puede tapar una zona donde falla siempre. Y contá los casos sin respuesta. Si los sacás de la cuenta, el programa mejora cada vez que se cae.

Con la hoja de arriba, el programa llega justo: 27 de 32, cuando 5 de cada 6 son 26,7. Es uno menos que Olga, y no hubo ningún error de los que no pueden pasar. Puede subir un escalón, a borradores que Olga aprueba.

## Lo que la sombra no muestra

**Los errores raros.** Que en 32 casos no haya habido uno grave no prueba que no exista. Si pasara en uno de cada 20, la probabilidad de no verlo en 32 casos es 0,95³², cerca de 19 %. Por eso hace falta la vuelta atrás aunque la prueba salga bien.

**Qué hace la gente con la respuesta.** Nadie la usó. No sabés si la van a leer o si va a ahorrar tiempo. Eso empieza a verse en el escalón siguiente.

Al terminar hay tres salidas: sube un escalón, se corrige y se repite, o se deja. Repetir pide casos nuevos. Si corregís mirando los 32 y volvés a medir con los mismos, medís cuánto los memorizaste.

## Qué dicen otros

Un hospital probó así un modelo que predice, mirando ecografías, qué bebés tienen un riñón obstruido. Con los datos del desarrollo, una medida de cuánto distingue los casos daba 0,90, donde 0,50 es tirar una moneda. En la prueba silenciosa bajó a 0,50. Encontraron las causas, corrigieron y volvió a quedar entre 0,85 y 0,91. Es un solo caso, contado en 2022 por quienes lo hicieron.

Neal Lathia, que trabajaba con modelos en producción, cuenta en 2020 que la sombra le mostraba la calidad de un modelo en días, y aclara que no dice si mejora el negocio.

Anthropic, que vende modelos, recomienda acordar los criterios por escrito antes de construir, correr al lado del proceso real y que gente del oficio puntúe a los dos. Lo cuenta desde proyectos con empresas grandes. En un negocio chico, reunir los casos puede llevar semanas y una sola persona puede tener que puntuar todo.
