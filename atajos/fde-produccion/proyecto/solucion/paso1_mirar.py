"""Paso 1. Mirar los datos y sacar un número. / Step 1. Look at the data and get a number."""

from datetime import datetime, timedelta
from statistics import median


def fecha_planilla(texto):
    """«05/10/2026» en la planilla es día/mes/año. Devolvé «2026-10-05».
    Si no es una fecha válida, lanzá ValueError: no la adivines.
    Esta ya está resuelta, como ejemplo para las otras dos.

    EN: "05/10/2026" in the spreadsheet is day/month/year. Return "2026-10-05".
    If it isn't a valid date, raise ValueError: don't guess.
    This one is already solved, as an example for the other two.
    """
    return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")


def fecha_app(texto):
    """«10/05/2026» en la app es mes/día/año. Devolvé «2026-10-05». Mismo trato para lo inválido.

    EN: "10/05/2026" in the app is month/day/year. Return "2026-10-05". Same rule for invalid text.
    """
    return datetime.strptime(texto, "%m/%d/%Y").strftime("%Y-%m-%d")


def espera(mensajes, tipo):
    """Cuánto esperó quien mandó un mensaje de ese tipo. Devolvé un par:
      - la mediana, en minutos, de los que tuvieron respuesta (None si no hubo ninguno);
      - cuántos siguen sin respuesta.
    «recibido» y «respondido» vienen como «2026-10-05 11:40». «respondido» puede ser None.

    EN: How long senders of that type of message waited. Return a pair: the median in minutes of
    those that got an answer (None if none did), and how many are still unanswered. "recibido"
    (received) and "respondido" (answered) look like "2026-10-05 11:40". "respondido" may be None.
    """
    formato = "%Y-%m-%d %H:%M"
    del_tipo = [m for m in mensajes if m["tipo"] == tipo]
    minutos = [(datetime.strptime(m["respondido"], formato) - datetime.strptime(m["recibido"], formato))
               / timedelta(minutes=1) for m in del_tipo if m["respondido"]]
    return (median(minutos) if minutos else None), len(del_tipo) - len(minutos)
