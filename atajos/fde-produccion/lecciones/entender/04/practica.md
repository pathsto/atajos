# Primera parte: que corra

1. Bajá el proyecto y entrá a la carpeta `proyecto`, como explica la [guía](../../../proyecto/LEEME.md).
2. Corré `python3 probar.py --solucion`. Tiene que terminar en `OK`. Si no, resolvelo antes de seguir: el problema está en la instalación y no en tu código.

**Corte.** Si llegaste hasta acá, la instalación está resuelta y podés seguir otro día.

# Segunda parte: tu código

3. Abrí los tres archivos de `datos/` y mirá las primeras diez filas de cada uno.
4. En `base/paso1_mirar.py`, leé `fecha_planilla`, que ya está resuelta, y completá `fecha_app` y `espera`.
5. Corré `python3 probar.py 1` hasta que pasen las cinco pruebas y después `python3 ver.py 1`.

Si una prueba falla, leé su nombre y abrí [test_paso1.py](../../../proyecto/pruebas/test_paso1.py): ahí está el ejemplo que no salió.

# Tercera parte: rompelo a propósito

En `fecha_app`, cambiá el formato para leer día/mes. Antes de correr nada, escribí qué esperás que pase. Después corré `ver.py 1` y las pruebas. ¿Cuál de los dos te avisó? Dejalo como estaba y comprobá que las pruebas vuelvan a pasar.

# Cuarta parte: decidir

**A.** Alguien propone detectar solo el formato: «Si el primer número es mayor que 12, es el día. Si no, es el mes». ¿Qué pasa con la planilla de esta semana?

**B.** Un taller de bicicletas ficticio midió cuánto tarda en contestar presupuestos, en minutos: 10, 20, 30 y 40. Otros dos pedidos siguen sin respuesta y ya llevan más de 40 minutos esperando. El taller informa: «La mediana es de 25 minutos». Escribí el informe completo. ¿Cuál es la mediana si contás los seis? ¿Podés saberla?

**C.** Reescribí la frase del problema de la mañana en la oficina con lo que muestran estos archivos. Decí qué parte sale de los datos de la semana, qué parte viste solo aquella mañana y una cosa que todavía no sabés.
