"""Los textos que se ven en pantalla, en español o en inglés. / On-screen text, in either language."""

import sys

EN = "--en" in sys.argv


def t(es, en):
    return en if EN else es


# Los valores guardados en las tablas quedan en español. Acá está su traducción para mostrar.
# EN: Values stored in the tables stay in Spanish. This is their translation for display.
_NOMBRES = {"entregado": "delivered", "ausente": "nobody home", "sin aviso": "no notice",
            "por confirmar": "to confirm", "confirmado": "confirmed", "inferido": "inferred",
            "sin resolver": "unresolved", "reclamo": "complaint", "consulta": "question", "pedido": "order",
            "ok": "ok", "sin respuesta": "no answer", "acierto": "right", "falla": "failure", "grave": "serious"}


def nombre(valor):
    return _NOMBRES.get(valor, valor) if EN else valor


def numero(x):
    """85.0 → 85; 2,64 en español y 2.64 en inglés."""
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s if EN else s.replace(".", ",")
