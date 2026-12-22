Un servicio ficticio tiene un objetivo de disponibilidad del 99,9 % durante un mes de 30 días. Medimos el tiempo que está disponible. Antes de hacer la cuenta, estimá si una hora entera de caída entra en ese margen.

## De porcentaje a minutos {ejemplo}

El presupuesto de error es la fracción que falta para llegar al total. Acá es 100 % − 99,9 % = 0,1 %.

El mes tiene 30 × 24 × 60 = 43.200 minutos. Multiplicá por 0,001 y obtenés 43,2 minutos. Una hora excede el presupuesto.

Si el objetivo fuera por solicitudes, con un millón de solicitudes entrarían mil fallidas. ¿Cuántos minutos son? Sin saber cómo se reparte el tráfico, esa cuenta no se puede hacer.

## Decidir antes del corte

Acordá qué cambios pueden seguir adelante si se agota el margen. La política de ejemplo del cuaderno de SRE de Google frena los lanzamientos ordinarios cuando se incumple el objetivo y deja excepciones para emergencias y correcciones de seguridad.

Pensá dónde ubicarías un cambio de color del botón de compra y dónde una reparación urgente.

## Para llevarte {llevarte}

==Restá las fallas en la misma unidad que usa el objetivo.== El presupuesto sirve para decidir si todos conocen la regla de antemano.
