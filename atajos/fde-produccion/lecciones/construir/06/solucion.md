# El código

```python
def evaluar(casos, respuestas):
    resultado = {"total": len(casos), "aciertos": 0, "fallas": [], "graves": []}
    for caso in casos:
        texto = respuestas.get(caso["mensaje"])
        nota = puntuar(caso, texto) if texto else "falla"
        if nota == "acierto":
            resultado["aciertos"] += 1
        else:
            resultado["graves" if nota == "grave" else "fallas"].append(caso["mensaje"])
    return resultado

def sale(actual, nueva):
    if actual["total"] != nueva["total"]:
        raise ValueError("no son los mismos casos / not the same cases")
    return not nueva["graves"] and nueva["aciertos"] >= actual["aciertos"]
```

`total` sale de los casos y no de las respuestas. Así, si una versión no contesta, el denominador no se achica. Está en [paso5_evaluar.py](../../../proyecto/solucion/paso5_evaluar.py).

**Tu prueba.** El caso que frena la regla equivocada tiene graves en las dos versiones, y menos en la nueva:

```python
assert sale(r(6, ["M-1", "M-2"]), r(8, ["M-2"])) is False
```

Si la actual tiene cero graves, «ninguna» y «no más que la actual» contestan lo mismo y la prueba no distingue nada. Para el otro caso sirven, por ejemplo, una versión con menos aciertos o con otro total.

Comparar los totales detecta el descuido más común. Dos pruebas distintas con la misma cantidad de casos lo pasarían. Guardar también los números de caso sería más seguro.

# Los dos casos abiertos

En los dos el dato estaba. En **M-16** el modelo recibió `momento=2026-10-06 12:20` y no lo usó: nada en las instrucciones de v1 pedía la hora. Alcanza con pedirla, y es lo que hizo v2. En **M-40** recibió `estado=sin aviso` y también la instrucción de no afirmar entregas sin confirmar. Escribió lo contrario. Repetir la instrucción con más énfasis no da ninguna garantía. Para ese estado conviene un texto fijo escrito por la oficina.

Sumar datos no arreglaría ninguna de las dos. Si hiciste la lección optativa «Por qué falló la respuesta», compará: ahí, en cuatro de las seis fallas, B, C, E y F, al modelo le faltaba el dato vigente.

# Engañá a la eval

`ver.py 5` cambia de opinión:

```text
  total             16    11    15
  fallas graves            0     0
¿v2 reemplaza a v1? sí
```

La respuesta es igual de peligrosa y la versión saldría. Las reglas no reconocen esa frase, la cuentan como una falla común y la decisión se toma sobre una nota equivocada. `probar.py 5` sí avisa, porque compara las reglas con la etiqueta puesta a mano: `'falla' != 'grave'`.

Una eval automática necesita que alguien lea una parte de los textos y compare. Sin esa lectura, cero fallas graves puede querer decir que nadie las vio.

# Decidir

**A.** Sigue v1, con una persona que aprueba cada envío. Sus 5 fallas son respuestas incompletas que la oficina puede completar.

1. Leer la respuesta de M-40 y buscar por qué afirmó una entrega sin aviso.
2. Corregir las instrucciones, o quitarle esa decisión al modelo: con «sin aviso» puede alcanzar un texto fijo.
3. Correr los 16 casos de nuevo, porque el arreglo puede romper otro.
4. Sumar casos sin aviso que nadie haya usado para corregir, y puntuarlos a mano.
5. Aplicar la misma regla.

**B.** Frenar borradores con una regla simple sirve como barrera adicional, y podés sumarla. El cero, en cambio, estaría garantizado: la misma regla descarta y pone la nota. «El bidón está en tu casa» pasaría la barrera y la eval tampoco lo marcaría como grave. Para medir la barrera hace falta otra vara, como las etiquetas de una persona.

**C.** No. Los casos se eligieron antes de ver el resultado, y ese es justo el que muestra a quién le haría daño v2: a alguien que no recibió nada. Si lo sacamos porque falla, la prueba ya no puede frenar nada. Si un caso está mal armado, se discute antes de la próxima corrida y se cambia para las dos versiones.

**D.** Puedo afirmar que v1 cumplió la regla en estos 16 casos. No puedo afirmar que no comete fallas graves: con ese 2 %, siete de cada diez pruebas como esta saldrían limpias. En un mes de 200 reclamos serían unas 4. Por eso la persona que aprueba se queda, y cada falla grave que frene entra en los casos de la próxima eval.

**E.** Según la regla, **no sale**: tiene una falla grave. Pero la actual tiene dos, y dejarla sola tampoco es seguro. Le diría eso al hotel: ninguna de las dos debería contestar sin que alguien revise. Mientras tanto, si hay que elegir cuál redacta borradores para esa persona, se puede defender la nueva, y es una decisión distinta de la que tomó la regla. Hay que escribirla como excepción, con quién la acepta y hasta cuándo.

# Meta intermedia

Si parás acá, ya tenés un problema con su número, un scope y un asistente que no manda nada sin aprobación.
