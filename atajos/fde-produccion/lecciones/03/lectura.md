# Lo que no entra también se firma

En la sodería ficticia, quien reclama una entrega espera una mediana de 80 minutos. La oficina cruza a mano su planilla de pedidos con los avisos de la app de reparto. El equipo propone un asistente que junte los dos datos y prepare un borrador de respuesta. Una persona lo revisa y lo envía.

Esta es la página que llevan a la reunión. Fija el **scope**, el alcance: qué se hace en esta versión y qué queda afuera.

| Parte | Lo acordado |
|---|---|
| Problema | Quien reclama espera una mediana de 80 minutos, medida en 8 reclamos de una mañana |
| Métrica | Minutos desde el reclamo hasta la primera respuesta con el estado de la entrega. Meta: mediana de 20 o menos |
| Límite | Ninguna respuesta afirma que algo se entregó si no hay un aviso que lo diga |
| Entra | Reclamos de entregas del día, en una zona. Estado del pedido y borrador |
| No entra | Tomar pedidos, cobrar, enviar sin revisión, promociones |
| Datos y accesos | Lectura de la planilla de pedidos y de los avisos de reparto. Los da el encargado |
| Riesgos | Avisos que faltan. Una sola mañana medida |
| Primera fecha | Cinco días hábiles desde el acceso |

Tapá la fila «Límite» y preguntate qué podría salir mal si solo existiera la métrica. La forma más rápida de contestar en 20 minutos es responder cualquier cosa. El límite dice qué daño no se acepta a cambio de velocidad.

## De horas a una fecha

El equipo estima 30 horas de trabajo y puede dedicarle 6 por día. Son 30 ÷ 6 = 5 días hábiles. Si el acceso llega el lunes 7 de septiembre a primera hora, la primera versión está al final del viernes 11. Si llega el miércoles 9, se corre al martes 15.

Escribir la dependencia le muestra al encargado qué retrasa la fecha. «El viernes está listo» esconde que hace falta algo de él.

## Contestar un agregado

La dueña pide que el asistente también tome pedidos. Pasalo por las tres preguntas. No acorta la espera de los reclamos. Necesita permiso para escribir en la planilla. Suma trabajo que no está en las 30 horas. Una respuesta posible:

> Lo anoto para la siguiente versión. Si lo sumamos ahora, la primera fecha se corre y no baja la espera de los reclamos. ¿Preferís cambiar la prioridad?

La pregunta es sincera. Si para ella los pedidos importan más, el problema elegido era otro y conviene saberlo antes de programar.
