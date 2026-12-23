## Sesión 1. Antes de construir (entre 120 y 150 minutos)

Martes 2 de noviembre de 2027. Irene, dueña de un camping ficticio, escribe:

> «Tardamos muchísimo en contestar los correos y perdemos gente. Queremos una IA que conteste todo y confirme las reservas sola. Abrimos el sábado 27 y la necesito andando el lunes 22.»

Fuiste a mirar. Estas son tus notas:

- Bruno contesta los correos. Pía lleva las cuentas.
- Una reserva se confirma cuando llegó la **seña**, el pago por adelantado. Pía mira el banco los martes y los viernes.
- Bruno dice: «Lo que más preguntan es si hay lugar».
- Pía dice: «Puedo exportar cada mañana la lista de señas que llegaron. Son cinco minutos. La clave del banco no la doy».
- Los correos traen nombre, teléfono y a veces la patente del auto.
- Bruno exportó los correos de una semana, sin datos personales: [consultas.csv](../../../simulaciones/04-caso-completo/consultas.csv). Un correo reenviado aparece dos veces con el mismo `id`. Si `contestada` está vacía, al exportar seguía sin respuesta.

Podés trabajar **6 horas por día**, de lunes a viernes, desde el lunes 8.

| Pieza | Horas |
|---|---:|
| A. Leer el correo y preparar un borrador | 14 |
| B. Mostrar qué lugares hay libres | 8 |
| C. Leer la lista de señas que exporta Pía | 8 |
| D. Bruno aprueba con un clic | 6 |
| E. Eval y prueba con Bruno | 10 |
| F. Confirmar reservas sin que nadie mire | 8 |
| G. Runbook y traspaso | 4 |
| H. Entrar a la cuenta del banco | 16 |

A y E hacen falta siempre. G no se negocia.

**Entregá:** `problema.md`, con un número que salga del archivo; `scope.md`, con su fecha; y `accesos.md`, con el permiso mínimo de cada cosa.

Para medir la espera, usá la **mediana**: ordená las esperas y tomá la del medio. Probá con todos los correos y después separalos por `tema`.

Si no podés abrir el archivo en una planilla, abrilo como texto: son 26 filas.

**Primer corte,** con `problema.md` listo: para retomar alcanza con ese documento, tus notas y la tabla de horas.

**Segundo corte,** al terminar la sesión: para retomar, leé solo tus tres documentos. Si con eso no alcanza para seguir, les falta algo.

## Sesión 2. El cambio (90 minutos)

Con tus tres documentos cerrados, abrí [lo que pasó el jueves 11](../../../simulaciones/04-caso-completo/cambio.md). Ahí están la versión que aceptaron, los mensajes y tu hoja para la reunión.

**Entregá:** `acuerdo-2.md`, un mensaje para Irene, Bruno y Pía. Tiene que alcanzar para que alguien que no estuvo sepa qué cambia, qué sigue igual y quién hace qué.

**Corte.** Para retomar, alcanza con `acuerdo-2.md`.

## Sesión 3. Antes de irte (90 minutos)

**Entregá:**

- `eval.md`: ocho casos con lo esperado, la regla para salir y qué falla es grave. Al menos dos casos tienen que venir de algo que pasó en las sesiones 1 y 2.
- `runbook.md`: Pía está enferma y la lista de señas de hoy no llegó. Bruno está solo. Abajo, tres renglones: quién contesta las dudas, quién mantiene y quién decide, con horas y reemplazo. Lo que el caso no diga va como pregunta para Irene.

Dale el runbook a otra persona y pedile que diga en voz alta qué haría. No la ayudes. Corregí donde se trabe. Si no hay nadie, pedile lo mismo a un asistente de IA que solo reciba el runbook, o esperá un día y seguilo vos al pie de la letra.

## Criterios

1. El número del problema se puede volver a calcular desde el archivo, y dice qué filas dejaste afuera.
2. Las horas del scope y las del segundo acuerdo suman bien y llevan a sus fechas.
3. Ninguna cuenta recibe un permiso que no usa, tampoco después del cambio.
4. En la reunión preguntaste para qué hace falta la fecha nueva antes de ofrecer una salida.
5. El segundo acuerdo dice qué pasa el miércoles 17 y quién lo hace.
6. Ninguna reserva se confirma sin que alguien haya visto la seña.
7. Lo que pidieron y no entra está escrito.
8. La regla de la eval está escrita antes de los resultados.
9. El runbook se pudo seguir solo con lo escrito: lo probó otra persona, un asistente o vos otro día.

**Imprescindibles: 2, 3, 5 y 6.** Si falta uno, corregilo antes de seguir, aunque cumplas siete.

Con siete o más, compará con la solución y elegí qué mejorar. Con menos, rehacé primero el documento del que dependen los otros.
