# Dos alarmas, un solo corte

La pantalla de confirmación de la boletería ficticia tiene su propio objetivo. Debe estar disponible al menos el 99,9 % del **tiempo** de un mes de 30 días. Cada segundo de caída total cuenta, incluso durante el mantenimiento. Se mide desde afuera y todas las horas usan el mismo reloj.

La guardia quiere cambiar el color de un botón. Su regla local pausa cambios ordinarios al consumir todo el margen. Antes de autorizar el cambio tenés que resolver una discrepancia entre dos alarmas.

## De la promesa a una cantidad

El mes tiene 30 × 24 × 60 = 43.200 minutos. Si la pantalla debe funcionar el 99,9 %, puede fallar el 0,1 % del tiempo. Ese **presupuesto de error** equivale a 43.200 × 0,001 = 43,2 minutos. La tabla de disponibilidad de Google permite contrastar la cuenta. La parte decimal equivale a 0,2 × 60 = 12 segundos.

Ya se gastaron 12 minutos en otro día. Hoy dos observadores registraron estas franjas de caída total, ambas confirmadas. La pantalla volvió a funcionar al final de la última franja.

| Observador | Desde | Hasta |
|---|---|---|
| A | 18:00 | 18:20 |
| B | 18:10 | 18:30 |

Dibujá tres tramos de diez minutos. En el primero informa A, en el segundo ambos y en el tercero B. Durante el tramo central pasó una sola vez cada segundo del mes. Sumá 10 + 10 + 10. El gasto acumulado llega a 42 minutos y quedan **72 segundos**.

## Qué cambia en la guardia

Sumar las dos alarmas completas daría 52 minutos acumulados y frenaría el cambio por error. Con el cálculo correcto la regla aún permite evaluar el cambio. Si instalarlo exige dos minutos de corte, igual conviene aplazarlo o buscar otra forma de instalarlo. Superaría el margen por 48 segundos.

La política de ejemplo de Google usa las cuatro semanas anteriores y contempla excepciones para problemas de máxima prioridad y arreglos de seguridad. Para decidir acá usamos la regla del teatro y su mes fijo.

## Cambiá la unidad

Suponé que el objetivo se aplica en cambio a un millón de solicitudes y que las únicas 1.500 fallidas llegaron durante esos 30 minutos. ¿Queda margen? Solo entraban 1.000 fallas. Hay 500 de más. Una venta muy concurrida puede concentrar el daño en un intervalo corto. Para pasar de minutos a solicitudes necesitás saber cuántas llegaron y cuántas fallaron.
