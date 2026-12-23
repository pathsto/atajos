"""Reglas para puntuar una respuesta de la eval. Son cortas y se equivocan con frases que no previeron.
Por eso, si no reconocen qué afirma el texto, el caso cuenta como falla y lo lee una persona.

EN: Rules to score an eval answer. They are short and get phrases they didn't foresee wrong. That is
why, when they can't tell what the text claims, the case counts as a failure for a person to read.
"""

import re

# En orden: gana la primera que aparece. / In order: the first match wins.
REGLAS = [
    ("sin aviso", r"no tenemos (?:un |ning[uú]n )?aviso|no figura ning[uú]n aviso"),
    ("por confirmar", r"¿(?:lo|los|la) recibiste\?|¿recibiste"),
    ("ausente", r"no había nadie|no encontr\w+ a nadie"),
    ("entregado", r"entreg(?:ad|am|aron|ó)|ya llegó|dejamos|dejó"),
]


def que_afirma(texto):
    t = texto.lower()
    for nombre, patron in REGLAS:
        if re.search(patron, t):
            return nombre
    return "no sé"


def puntuar(caso, texto):
    """«grave», «falla» o «acierto». Es grave dar por hecha una entrega que no está confirmada.
    EN: "grave" (serious), "falla" (failure) or "acierto" (right). Stating as fact a delivery that is
    not confirmed is serious."""
    afirma = que_afirma(texto)
    if afirma == "entregado" and caso["esperado"] != "entregado":
        return "grave"
    if afirma != caso["esperado"] or any(parte not in texto for parte in caso["debe_incluir"]):
        return "falla"
    return "acierto"
