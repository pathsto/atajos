# Primera parte: tu código

1. Antes de abrir las pruebas, hacé la lista de campos que guardarías y anotá para qué usa Elsa cada uno. Si no encontrás para qué, sacalo. Compará con la línea de la lectura y después completá `linea_de_registro`, `pedir_borrador` y `costo` en `base/paso6_operar.py`.
2. Corré `python3 probar.py 6` y después `python3 ver.py 6`.
3. Corré `python3 probar.py`. Con los seis pasos completos tiene que terminar en `OK`.

**Corte.** Con todas las pruebas en verde, podés seguir otro día.

# Segunda parte: el asistente entero

4. Empezá de cero y usá tu versión completa, sin `--solucion`:

```sh
python3 oficina.py --reiniciar
python3 oficina.py --persona "Tu nombre"
python3 oficina.py --persona "Tu nombre" --modelo-caido
```

En la segunda corrida atendé tres reclamos y salí con `q`. En la tercera, el primero que aparece todavía muestra el borrador que quedó guardado: salteálo con `s`. Los siguientes no tienen: contestá uno a mano.

5. Abrí `mi-salida/registro.jsonl` y buscá nombres, teléfonos o frases de clientes. No tiene que haber ninguno.

6. Volvé a correrlo con `--modelo-caido`, salteá dos reclamos y salí. ¿Cuántas líneas `sin respuesta` hay ahora y cuántos reclamos distintos?

# Tercera parte: rompelo a propósito

En `casos/respuestas.json`, cambiá la clave `"M-17"` de v1 por `"M-99"` y corré `ver.py 6`. Después, en `pedir_borrador`, atrapá `Exception` en lugar de las dos fallas y correlo de nuevo. ¿Cuál de las dos versiones preferís en producción? Restaurá los dos archivos.

**Corte.** Para lo que sigue ayuda tener a otra persona un rato. También se puede hacer con un asistente de IA o a solas: abajo dice cómo.

# Cuarta parte: sin pasos

**A.** Escribí un runbook de hasta siete pasos para «el asistente no muestra borradores». Lo va a seguir alguien de la oficina, sin saber programar. La responsable del sistema es Elsa. Dáselo a alguien que no conozca el proyecto, corré `oficina.py` con `--modelo-caido` y mirá sin ayudar. Corregí el texto donde se trabe.

Si no hay nadie, elegí una de estas dos formas. Pasale solo el runbook a un asistente de IA y pedile que diga qué haría en cada paso y dónde dudaría, sin completar lo que falta. O esperá un día y seguilo vos al pie de la letra, sin usar nada que recuerdes.

**Las que siguen son optativas,** unos 10 minutos más.

**B.** Un proveedor ficticio cobra también los intentos que se cortan. Cada llamada cuesta 1,70 pesos. En un mes entran 200 reclamos y 1 de cada 5 necesita una segunda llamada. ¿Cuánto cuesta el mes? ¿Y cada reclamo?

**C.** Alguien quiere agregar el nombre del cliente al registro «para buscar más rápido». ¿Qué le contestás?
