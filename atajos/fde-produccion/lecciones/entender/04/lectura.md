# ¿Cuánto tardamos en contestar?

En la mañana que pasaste en la sodería, quien reclamaba esperó una mediana de 80 minutos. Eran ocho reclamos. ¿Pasa lo mismo en una semana entera? La dueña te da acceso a los archivos del 5 al 9 de octubre de 2026. Antes de construir algo, tu trabajo es devolverle una frase con un número que se pueda volver a calcular.

- **Qué necesitás:** Python 3.11 o más nuevo, saber usar una terminal y haber escrito programas cortos con funciones, listas, diccionarios y `for`. También vas a usar `raise`, `try` y `with`. Prueba rápida: si podés recorrer una lista de diccionarios y contar cuántos tienen `"tipo": "reclamo"`, podés empezar.
- **Qué queda hecho:** el proyecto corriendo en tu computadora, `paso1_mirar.py` con sus pruebas en verde y el problema escrito con su número.
- **Tiempo:** entre 60 y 90 minutos. Es una estimación que todavía no medimos.

Este es el comienzo de un proyecto que se hace en varias sesiones. Al final vas a tener un asistente que junta lo que se sabe de cada reclamo, propone una respuesta y espera a que alguien la apruebe. La [guía del proyecto](../../../proyecto/LEEME.md) dice cómo bajarlo y qué hay en cada carpeta.

| Archivo | Qué trae | Cómo escribe la fecha |
|---|---|---|
| `datos/pedidos.csv` | La planilla de la oficina | día/mes/año |
| `datos/avisos.jsonl` | Lo que avisó la app de entregas, un aviso por línea | mes/día/año |
| `datos/mensajes.jsonl` | Lo que escribieron los clientes, con el tipo que le puso la oficina | año-mes-día |

Los arma [un script con semilla fija](../../../proyecto/generar_datos.py), y por eso a todos nos dan los mismos archivos.

## Contar antes de limpiar

Esto imprime el paso 1 cuando está completo:

```text
PLANILLA
  63 filas, 60 pedidos distintos, 3 filas repetidas
  sin bidones: 2   sin zona: 1
  05/10/2026 -> 2026-10-05
AVISOS DE LA APP
  59 avisos, 55 eventos distintos, 4 repetidos
  sin número de pedido: 2
  10/05/2026 -> 2026-10-05
```

Mirá las dos fechas. La semana va del 5 al 9 de octubre, así que ninguna fecha de los archivos tiene un número mayor que 12 en el lugar del día. Si leés `10/05/2026` como día/mes, Python devuelve el 10 de mayo sin quejarse. El programa anda y los dos sistemas dejan de coincidir. El formato lo confirmó quien carga cada sistema. Los datos solos no lo dicen.

## El número

```text
MENSAJES           cantidad  mediana (min)  sin respuesta
  reclamo                16             85              1
  pedido                 14             25              0
  consulta               10             28              0
```

La mediana de 85 minutos es la de los 15 reclamos que tuvieron respuesta. Falta uno, al que nadie le contestó. Si lo sacás sin decirlo, el peor caso de la semana desaparece del informe. Por eso la función devuelve dos cosas: la mediana y cuántos quedaron afuera.

Los 80 minutos eran de una mañana y estos 85, de otra semana. Que se parezcan le da más respaldo al número. Desde acá se usa el de la semana, porque sale de más casos.

La mediana es el valor del medio cuando ordenás todos. Se usa acá porque un solo reclamo de 240 minutos movería mucho un promedio.

## Una función resuelta, para empezar

`fecha_planilla` ya está escrita. Es corta y toma dos decisiones:

```python
def fecha_planilla(texto):
    return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")
```

La primera es **decir el formato** en vez de pedirle a una función que lo adivine. La segunda es **dejar que falle**: con «31/02/2026», `strptime` lanza `ValueError` y el programa se detiene en la fila que está mal. Las otras dos funciones las escribís vos con el mismo criterio. Para `espera` te sirven dos cosas: restar dos fechas de `strptime` da una duración, y `statistics.median` calcula la mediana.
