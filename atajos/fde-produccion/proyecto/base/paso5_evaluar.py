"""Paso 5. Comparar dos versiones y decidir. / Step 5. Compare two versions and decide."""

from comun.juzgar import puntuar


def evaluar(casos, respuestas):
    """casos es una lista de dicts con «mensaje». respuestas va de número de mensaje a texto.
    Usá puntuar(caso, texto), que devuelve «acierto», «falla» o «grave». Devolvé un dict con:
      total: cuántos casos hay;  aciertos: cuántos salieron bien;
      fallas y graves: listas de números de mensaje, en el orden de los casos.
    Un caso sin respuesta cuenta como falla. No lo saltees: achicaría el total.

    EN: casos is a list of dicts with "mensaje". respuestas maps message number to text. Use
    puntuar(caso, texto), which returns "acierto" (right), "falla" (failure) or "grave" (serious).
    Return a dict with total, aciertos (count), and fallas and graves (lists of message numbers, in
    case order). A case with no answer counts as a failure. Don't skip it: that would shrink the total.
    """
    raise NotImplementedError("Paso 5: completá evaluar / Step 5: fill in evaluar")


def sale(actual, nueva):
    """True si la versión nueva puede reemplazar a la actual. Recibe dos resultados de evaluar.
    La regla se escribió antes de correr: ninguna falla grave y, por lo menos, tantos aciertos como
    la actual. Si los totales difieren, lanzá ValueError: no corrieron los mismos casos.

    EN: True if the new version may replace the current one. Takes two results from evaluar. The rule
    was written before running: no serious failures and at least as many right as the current one.
    If the totals differ, raise ValueError: they didn't run the same cases.
    """
    raise NotImplementedError("Paso 5: completá sale / Step 5: fill in sale")
