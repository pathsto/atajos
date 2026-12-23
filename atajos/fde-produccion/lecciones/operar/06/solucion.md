# Lo que sale de los datos

Son 36 préstamos, con una fila repetida en la planilla.

| Estado | Cantidad |
|---|---:|
| Devueltos, confirmados | 25 |
| Devueltos, inferidos | 1 |
| Pendientes, todos vencidos | 8 |
| Sin resolver | 2 |

De los 25 confirmados, 4 volvieron tarde. Y el número que cambia la conversación: de los **14 recordatorios** enviados a mano, **5 eran por herramientas ya devueltas**. Los recibieron 4 personas, porque S-34 recibió dos.

# Una página posible

> **El problema.** De los 14 recordatorios que mandaron, 5 eran por una herramienta que ya estaba devuelta. La devolución estaba en el buzón. Es una sola tanda de préstamos, y no sabemos si el enojo viene de ahí.
>
> **Recomendación.** No pongan un bot que escriba solo. Haría lo mismo que hoy, más rápido. Empecemos por una lista revisada que se arma cada lunes.
>
> **Hoy.** Escribirles a los 8 pendientes: T-204, T-209, T-211, T-218, T-221, T-227, T-233 y T-236. No escribirles a T-207 ni a T-222: hay una hidrolavadora devuelta sin número y puede ser cualquiera de las dos. Alguien tiene que mirar el estante.
>
> **El texto.** «Hola. No tenemos registrada la devolución de la escalera que vencía el 14. Si ya la trajiste, avisanos y lo corregimos.» Es fijo. No hace falta un modelo.
>
> **Lo que no puede pasar.** Reclamarle a quien ya devolvió. Lo frenan dos cosas: el programa deja afuera los casos sin resolver, y Marta, que coordina los lunes, lee la lista antes de mandar.
>
> **Para seguir.** Disculparse con las 4 personas que los recibieron. Dos de ellas, S-19 y S-04, tienen otra herramienta pendiente: conviene decir las dos cosas en un solo mensaje. Revisar el lunes que viene cuántos recordatorios fueron equivocados: la meta es cero. Si se repite, buscar qué lecturas faltan.

Marta es un nombre inventado para el ejemplo. En la tuya va la persona que hayas elegido, y falta que acepte.

# El código

La solución entera es [solucion.py](../../../proyecto/segundo/solucion.py). Estas son sus decisiones.

**Las revisiones.** Se guarda la revisión más alta de cada lectura. Procesar cada número una sola vez, como en la sodería, acá está mal: la primera que llega puede ser la equivocada. L-706 decía T-227 y la corrección dice T-201. Con la primera, alguien que no devolvió quedaría como devuelto.

```python
if l["lectura"] not in lecturas or l["revision"] > lecturas[l["lectura"]]["revision"]:
    lecturas[l["lectura"]] = l
```

**La hora.** Primero se resta y después se compara el día. Si comparás el día en UTC, las devoluciones de después de las 21 caen al día siguiente. Con estos datos, las tardías pasan de 4 a 7: tres personas que cumplieron figurarían como morosas.

**Lo confirmado va antes.** Las lecturas con número se aplican todas primero. Recién ahí se buscan los préstamos posibles para las que no lo tienen.

**Recordatorios y personas.** El programa devuelve números de recordatorio. Para saber a cuántas personas les llegaron hay que buscar cada préstamo en la planilla y contar los `socio` distintos.

**Lo inferido no acusa.** Un recordatorio se cuenta como equivocado solo si hay una lectura confirmada anterior.

Usar SQLite, clases o una sola función larga también está bien si las pruebas pasan. Una tabla ayuda si la importación se va a correr todos los días. Para un informe semanal que se rehace entero, alcanza con leer los archivos.

# Tres roturas para comparar con las tuyas

| Qué se rompe | Qué se ve |
|---|---|
| No restar las tres horas | Las tardías pasan de 4 a 7 |
| Quedarse con la última lectura que llegó | Los recordatorios equivocados bajan de 5 a 4 |
| Asignar la lectura sin número a la primera posible | «A revisar» queda vacía y aparece un pendiente de más para reclamarle |

La última es la peor. Le escribiría a una de las dos personas de la hidrolavadora, que quizás la devolvió.

# Si llegaste a otra recomendación

Un envío automático se puede defender para los 8 pendientes si el texto pregunta en vez de reclamar, si los casos sin resolver nunca entran y si alguien responde por él. Tiene que decir también cómo se frena y qué pasa con quien contesta «ya lo devolví». Un modelo se justifica si aparece una tarea que el texto fijo no hace, por ejemplo entender esas respuestas, y con una eval antes.

Si te faltaron dos o más puntos de la lista, elegí uno, corregilo y volvé a leer tu página como si fueras la coordinadora.
