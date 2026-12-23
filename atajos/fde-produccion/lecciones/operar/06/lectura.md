# «Un bot que le escriba a todo el que no devuelve»

Este es uno de los dos cierres del curso. Hacé uno para terminar; el otro, [«El pedido cambia a mitad de camino»](../../cliente/09/lectura.md), queda para después. Si venís siguiendo el orden de la app, hacé antes la etapa «Usarlo con un cliente» y volvé acá para terminar.

Una biblioteca de herramientas ficticia presta taladros, escaleras y lijadoras a la gente del barrio, por siete días. La coordinadora te escribe:

> Nos devuelven tarde o no nos devuelven. Cada lunes mandamos recordatorios a mano y la gente se enoja. Queremos un bot que le escriba solo a todo el que no devuelve. Te paso lo que tenemos. Hoy es lunes 16 de noviembre de 2026.

- **Qué necesitás:** haber hecho un caso parecido de punta a punta. Este no trae pasos.
- **Qué queda hecho:** un programa que resuelve el caso, la recomendación para la coordinadora y tu propia lista de lo que comprobaste.
- **Tiempo:** entre 4 y 6 horas, en dos o tres sesiones. Es una estimación sin medir.

## Los archivos

Están en `proyecto/segundo/datos/`.

| Archivo | Qué es | Lo que confirmó quien lo carga |
|---|---|---|
| `prestamos.csv` | La planilla de préstamos | Las fechas son día/mes/año. Vence al terminar el día que figura. Cada préstamo tiene un número propio |
| `buzon.jsonl` | Las lecturas del buzón de devolución | La hora está en UTC, que se marca con una `Z`. La hora del barrio es siempre tres horas menos |
| `recordatorios.csv` | Los que ya se mandaron, a mano | La hora es la del barrio |

Esta vez también leés vos los archivos. En [datos.py](../../../proyecto/comun/datos.py) tenés un ejemplo de cómo se abre un CSV y un JSONL.

Sobre el buzón contaron tres cosas más:

- Puede mandar la misma lectura más de una vez.
- Cuando una voluntaria corrige una lectura, sale otra con el mismo número y `revision` más alta. Vale la más alta. No siempre llega última.
- A veces no lee el número de préstamo y anota solo el tipo de herramienta. En estos archivos nunca hay dos lecturas así del mismo tipo.

## El contrato

Tu programa va en [resolver.py](../../../proyecto/segundo/resolver.py), que explica qué tiene que devolver. Las pruebas miran el resultado con cinco juegos de datos, así que no alcanza con acertar los de la carpeta.

Tres definiciones para que hablemos de lo mismo. **Pendiente** quiere decir que ninguna lectura dice que volvió. **Sin resolver**, que hay una lectura que podría ser de ese préstamo o de otro. Un préstamo es **posible** para una lectura sin número si es de ese tipo de herramienta, ya había salido ese día y no tiene una devolución confirmada.

## Lo que no te decimos

Qué problema hay detrás del pedido, si hace falta un modelo, qué falla sería grave y qué le conviene hacer a la coordinadora el lunes. Eso es parte del trabajo.
