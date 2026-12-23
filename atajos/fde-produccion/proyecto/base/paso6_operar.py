"""Paso 6. Dejarlo andando sin vos. / Step 6. Leave it running without you."""


def linea_de_registro(datos):
    """datos es un dict con todo lo que el programa tiene a mano, también nombre, teléfono, texto y
    el error. Devolvé otro solo con lo que puede ir al registro. Con esa línea hay que poder
    encontrar el caso, saber cuándo se llamó, con qué versión y si contestó, y calcular el costo.
    Nada más. Mañana alguien puede sumar un campo con datos personales: tampoco tiene que pasar.

    EN: datos is a dict with everything the program has at hand, including name, phone, text and
    error. Return another with only what may go in the log. From that line it must be possible to
    find the case, know when the call was made, with which version and whether it answered, and work
    out the cost. Nothing else. Someone may add a field with personal data tomorrow: that one must
    not get through either.
    """
    raise NotImplementedError("Paso 6: completá linea_de_registro / Step 6: fill in linea_de_registro")


def pedir_borrador(modelo, prompt, clave, timeout=10):
    """Llamá a modelo.responder(prompt, clave, timeout=timeout). Devolvé un dict con texto,
    resultado, tokens_entrada y tokens_salida.
      - Si contesta: resultado «ok» y lo que devolvió.
      - Si lanza TimeoutError o ConnectionError, o si el texto llega vacío: texto None y resultado
        «sin respuesta». En los dos primeros casos los tokens van en 0, porque no los sabemos.
    Otros errores no los atrapes: son fallas del programa y hay que verlas.

    EN: Call modelo.responder(prompt, clave, timeout=timeout). Return a dict with texto, resultado,
    tokens_entrada and tokens_salida. If it answers: resultado "ok" and what it returned. If it raises
    TimeoutError or ConnectionError, or the text comes back empty: texto None and resultado
    "sin respuesta" (no answer). In the first two, tokens are 0 because we don't know them. Don't
    catch other errors: they are bugs in the program and need to be seen.
    """
    raise NotImplementedError("Paso 6: completá pedir_borrador / Step 6: fill in pedir_borrador")


def costo(lineas, precio_entrada, precio_salida):
    """Cuánto costaron todas las líneas del registro. Los precios son por millón de tokens.
    Cuentan todas las llamadas, también las que no terminaron en un envío.

    EN: What all the log lines cost. Prices are per million tokens. Every call counts, including
    those that didn't end up being sent.
    """
    raise NotImplementedError("Paso 6: completá costo / Step 6: fill in costo")
