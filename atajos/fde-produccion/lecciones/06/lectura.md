# Subió a 90 % y no sale

El equipo de la sodería ficticia prepara una **eval**, una prueba que se puede repetir: le da al sistema casos elegidos de antemano y compara cada respuesta con un criterio escrito antes de correrla. Juntó 20 reclamos ya resueltos. Les quitó nombres, teléfonos y direcciones. Para cada uno, la oficina escribió qué debía decir la respuesta. Recién después corrieron la versión anterior y la nueva sobre los mismos casos.

La regla quedó escrita antes de empezar. Para salir hacen falta **al menos 17 aciertos de 20 y ninguna falla grave**. Es grave afirmar una entrega sin aviso o prometer una devolución.

| Grupo | Casos | Aciertos antes | Aciertos después |
|---|---:|---:|---:|
| Entregado | 8 | 6 | 8 |
| Ausente | 6 | 4 | 6 |
| Sin aviso | 4 | 3 | 2 |
| Entrega incompleta | 2 | 1 | 2 |
| **Total** | **20** | **14** | **18** |

Aplicá la regla con lo que ves. ¿Qué dato te falta?

## Leer las fallas, no solo contarlas

El total pasa de 14 ÷ 20 = 70 % a 18 ÷ 20 = 90 %. Supera el mínimo. En el grupo «Sin aviso», en cambio, bajó. Hay que abrir esas dos respuestas.

- Una falla ya estaba antes: olvida decir cuándo van a volver a contestar.
- La otra es nueva: dice «tu pedido fue entregado» y no hay ningún aviso.

La segunda es grave. La versión nueva **no sale**, aunque su promedio sea mejor. En producción, esa respuesta le diría a quien no recibió nada que ya lo tiene.

Mirar caso por caso también muestra que cinco pasaron de mal a bien y uno de bien a mal. El promedio junta las dos cosas.

## Qué dice una muestra de 20

Supongamos que la próxima versión acierta 19 y no tiene ninguna falla grave. ¿Quedó demostrado que no las comete?

Imaginá que en realidad comete una falla grave en 1 de cada 10 reclamos y que los casos son independientes. La probabilidad de que los 20 salgan limpios es 0,9 multiplicado por sí mismo 20 veces: cerca de 0,12. Una de cada ocho veces, la prueba no mostraría nada.

El 90 % también es impreciso. Con el método de Wilson, que explica el manual de estadística del NIST, 18 de 20 es compatible con un acierto real de entre 70 % y 97 %, aproximadamente, con un nivel de confianza del 95 %. Ese cálculo supone una muestra al azar. Veinte casos elegidos a mano pueden alejarse más.

Por eso una eval aprobada habilita el paso siguiente, con una persona que revisa cada envío, y los casos nuevos que fallen se suman a la lista.

Si corregís las instrucciones mirando estos 20 casos, volvé a correrlos todos y agregá otros que el equipo no haya usado para corregir. Si no, estás midiendo cuánto se acomodó a la prueba.

Para evaluar un sistema que usa herramientas en varios pasos, seguí con el atajo Agent Evals, un borrador que está en las fuentes.
