# Primera parte: tu código

1. Completá `sin_repetir` en `base/paso2_unir.py`. Corré `python3 probar.py 2`: dos de las siete pruebas ya tienen que pasar. Es un buen lugar para cortar.
2. Completá `unir`. Hacelo en tres vueltas y corré las pruebas después de cada una: primero los avisos con número, después los pedidos sin aviso y al final los avisos sin número. Después de la segunda vuelta pasan tres. Las otras cuatro necesitan los avisos sin número.
3. Corré `python3 ver.py 2`, que usa también tu paso 1. Antes, anotá cuántos pedidos esperás que queden sin confirmar.

Si `ver.py` da un total distinto de 60 pedidos, revisá que `unir` devuelva una fila por pedido, incluso cuando no hay ningún aviso.

**Corte.** Con las siete pruebas en verde, podés seguir otro día.

# Segunda parte: rompelo a propósito

Hacé que `unir` se quede con el último aviso de la lista en lugar del más reciente. Anotá qué renglón de `ver.py 2` va a cambiar y en cuánto. Correlo. Después encontrá, solo con los archivos de `datos/`, a qué cliente le habrías contestado mal. Volvé a dejarlo bien.

# Tercera parte: decidir

**A.** La dueña pregunta: «¿Cuántos bidones se entregaron el miércoles 7?». Son los pedidos P-325 a P-336. Calculá entre qué mínimo y qué máximo, según los avisos, si cada entrega fue del pedido completo. Podés hacerlo a mano con `ver.py 2` y la planilla.

**B.** Ese miércoles C-19 escribe: «Pedí dos veces para hoy y no entiendo qué llegó». C-15, que espera P-327, escribe: «¿Vienen hoy o no vienen?». Escribí qué le podés decir a cada uno y qué averiguarías antes.

Lo que sigue es en otro lugar, con el mismo problema.

Una biblioteca ficticia registra préstamos. El 3 de noviembre, la socia S-8 tenía tres libros para devolver: L-1, L-2 y L-3. Llegan estos avisos del buzón:

| Aviso | Libro | Socia | Momento | Estado |
|---|---|---|---|---|
| B-1 | L-1 | S-8 | 10:00 | Devuelto |
| B-2 | (vacío) | S-8 | 10:01 | Devuelto |

**C.** Escribí el respaldo de cada libro.

**D.** A la tarde alguien encuentra L-3 en el estante y carga el aviso B-3: L-3, S-8, 10:02, devuelto. ¿Cómo quedan los tres? ¿Qué habría pasado si a la mañana el programa hubiera guardado L-2 y L-3 como devueltos?

**E.** S-8 pregunta a la mañana si le falta devolver algo. Escribí la respuesta en una o dos frases.
