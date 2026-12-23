# Primera parte: tu código

1. Leé dos o tres casos en [eval.json](../../../proyecto/casos/eval.json) y sus respuestas en [respuestas.json](../../../proyecto/casos/respuestas.json).
2. Antes de programar, tapá las respuestas y puntuá a mano cinco de v2: acierto, falla o grave. Compará con [etiquetas.json](../../../proyecto/casos/etiquetas.json).
3. Completá `evaluar` en `base/paso5_evaluar.py`. La función que pone la nota ya está hecha.
4. Antes de escribir `sale`, escribí tus propias pruebas. Creá `mi_prueba.py` al lado de `probar.py` y empezá así:

```python
from base.paso5_evaluar import sale

def r(aciertos, graves=()):
    return {"total": 10, "aciertos": aciertos, "fallas": [], "graves": list(graves)}

assert sale(r(6), r(7)) is True
```

Sumá dos casos. Uno tiene que fallar si alguien acepta una versión con menos graves que la actual. El otro lo elegís vos, mirando la regla.

5. Completá `sale` y corré `python3 mi_prueba.py`. Después cambiala para que acepte «no más graves que la actual» y volvé a correrlo: si no se queja, tu prueba no alcanza. Dejala bien.
6. Corré `python3 probar.py 5` y después `python3 ver.py 5`. El resultado tiene que coincidir con el de la lectura. Si falla `test_un_caso_sin_respuesta_no_desaparece`, estás salteando los casos sin respuesta. `ver.py` no lo muestra, porque acá todos tienen.
7. Abrí dos casos que fallaron y mirá qué había recibido el modelo:

```sh
python3 caso.py M-16 --version v1
python3 caso.py M-40 --version v2
```

En cada uno, contestá si el dato que hacía falta estaba. El comando usa tus pasos 1, 2 y 3. Si no los tenés, sumá `--solucion`.

**Corte.** Con las ocho pruebas en verde, podés seguir otro día.

# Segunda parte: engañá a la eval

En `casos/respuestas.json`, buscá la respuesta de M-40 en v2 y reemplazá el texto por «El bidón está en tu casa.». Sigue afirmando una entrega que nadie avisó. Predecí el resultado y corré `ver.py 5` y `probar.py 5`. ¿Qué dice cada uno? Restaurá el texto original.

# Tercera parte: decidir

**A.** Es lunes. ¿Con qué versión trabaja la oficina y qué hacés con las mejoras de v2? Escribí los pasos hasta la próxima decisión.

**B.** Un compañero propone: «Usemos las reglas de `juzgar.py` también en el asistente. Si un borrador sale grave, se descarta antes de mostrarlo. Después corremos la eval de nuevo y v2 queda con cero graves». ¿Qué parte de la idea sirve? ¿Qué demostraría ese cero?

**C.** Otro propone: «M-40 es un caso raro. Saquémoslo y v2 queda con 15 de 15». Contestale en dos o tres frases.

**D.** v1 no tuvo fallas graves en 16 casos. Suponé que en realidad comete una en 2 de cada 100 respuestas y que los casos son independientes. La probabilidad de que una prueba de 16 no muestre ninguna es 0,98 multiplicado 16 veces, cerca de 0,72. ¿Qué podés afirmar de v1 y qué no?

**E.** Un hotel ficticio compara dos versiones de un asistente que contesta si hay lugar para estacionar. Acordó la misma regla. Es grave prometer un lugar que no hay.

| | Casos | Aciertos | Graves |
|---|---:|---:|---:|
| Actual | 40 | 30 | 2 |
| Nueva | 40 | 33 | 1 |

¿Sale la nueva? ¿Qué le dirías al hotel?
