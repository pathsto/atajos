# El código

```python
CAMPOS = ("momento", "mensaje", "pedido", "version", "resultado", "tokens_entrada", "tokens_salida")

def linea_de_registro(datos):
    return {c: datos[c] for c in CAMPOS if c in datos}

def pedir_borrador(modelo, prompt, clave, timeout=10):
    try:
        r = modelo.responder(prompt, clave, timeout=timeout)
    except (TimeoutError, ConnectionError):
        return {"texto": None, "resultado": "sin respuesta", "tokens_entrada": 0, "tokens_salida": 0}
    hay = bool(r["texto"] and r["texto"].strip())
    return {**r, "texto": r["texto"] if hay else None, "resultado": "ok" if hay else "sin respuesta"}
```

Un texto vacío cuenta como «sin respuesta» y conserva sus tokens, porque esa llamada sí informó cuánto consumió. `costo` está en [paso6_operar.py](../../../proyecto/solucion/paso6_operar.py).

**La lista de campos.** `mensaje` y `pedido` llevan al caso. `momento` dice cuándo falló. `version` y `resultado` permiten contar. Los tokens dan el costo. Si anotaste otro campo, tiene que servir para una pregunta que esos siete no contesten. El teléfono o el nombre no pasan esa prueba: el número de mensaje ya lleva hasta ahí.

**Contar reclamos.** Si seguiste los pasos y saliste en el reclamo siguiente, quedan 4 líneas `sin respuesta` de 3 reclamos: M-16, M-17 dos veces y M-18. Cuentan las que se mostraron, aunque las hayas salteado.

# Rompelo a propósito

Con las dos fallas esperadas, el programa se detiene y dice `KeyError: 'M-17'`. Con `Exception`, termina y muestra esto:

```text
SEMANA NORMAL
  ok              14
  sin respuesta    2
```

Parece que el modelo estuvo lento dos veces. Una era un error nuestro y así nadie lo va a buscar. Prefiero que se vea. En un programa que atiende gente todo el día se puede hacer algo intermedio: seguir con el próximo reclamo y registrar ese caso con otro resultado, por ejemplo «error del programa», que le llegue a Elsa. Lo que no conviene es que las dos cosas tengan el mismo nombre.

# Sin pasos

**A.** Un runbook posible:

1. **Reconocerlo.** En dos reclamos seguidos dice «no hay, el modelo no respondió».
2. **Seguir atendiendo.** El estado y la hora que muestra la pantalla sirven. Escribí la respuesta con la opción `e` y aprobala.
3. **Cuidado.** Si el respaldo no es «confirmado», no asegures la entrega. Preguntá.
4. **Probar.** Abrí cualquier página en la misma computadora. Si no abre, el problema es internet: llamá al proveedor de conexión.
5. **Si internet anda,** salí con `q`, esperá diez minutos y volvé a abrir el asistente.
6. **Comprobar.** Dos reclamos seguidos muestran borrador, y lo que dicen coincide con el estado.
7. **Si sigue igual,** avisá a Elsa con la hora y los números de mensaje. No le mandes el texto ni el teléfono del cliente.

El tuyo puede tener otros tiempos. Tiene que decir cómo atender mientras tanto, cómo comprobar que se arregló y a quién llamar. El fake model no usa internet, así que el paso 4 vale para el día en que haya un modelo real.

**B, optativa.** Son 200 + 40 = 240 llamadas. 240 × 1,70 = **408 pesos** por mes. Cada reclamo cuesta 408 ÷ 200 = **2,04 pesos**. Con 1,70 por reclamo te habrías olvidado de los segundos intentos.

**C, optativa.** El número de mensaje ya lleva al caso, en un sistema que tiene su propio acceso. Copiar el nombre crea otro lugar para proteger y borrar. Si buscar es lento, conviene mejorar la búsqueda por número o por hora. Si de verdad hiciera falta, lo decide quien responde por los datos, con quién lo ve y hasta cuándo se guarda.
