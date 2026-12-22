Supongamos que hay varias copias de la boletería en marcha. Si una se apaga, ¿las demás pueden seguir vendiendo entradas? Antes de contestar, pensá qué pasaría si todas necesitaran el mismo archivo guardado en la máquina que se apagó.

## Qué probaba Netflix {ejemplo}

En 2011 Netflix contó que Chaos Monkey desactivaba al azar instancias en producción durante la jornada laboral. Una instancia es una copia en ejecución de un sistema. El equipo quería descubrir si perder una afectaba a sus clientes cuando todavía había gente disponible para intervenir.

Los principios de ingeniería del caos proponen describir primero el comportamiento normal y limitar el alcance de cualquier daño.

## Diseñá el ensayo en papel

En una copia aislada de la boletería ficticia, imaginá reservas de prueba y capacidad de sobra. Medí qué proporción de reservas se completa con la carga habitual. Tu hipótesis es que esa proporción se mantendrá al perder una instancia.

Anotá qué observarías para detener el ensayo. Si dejan de completarse reservas, recuperá la instancia y comprobá que la proporción vuelva al nivel previo. Revisá qué compartían las copias antes de repetir.

## Para llevarte {llevarte}

==Definí qué debería seguir funcionando y hasta dónde puede llegar el daño.== Contar máquinas encendidas deja afuera a quien intenta comprar.
