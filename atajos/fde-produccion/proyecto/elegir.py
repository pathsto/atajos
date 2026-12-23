"""Elige qué versión de cada paso se usa: tu código (base/) o el de referencia (solucion/).
EN: Picks which version of each step to use: your code (base/) or the reference one (solucion/).
"""

import importlib
import os

PASOS = {1: "paso1_mirar", 2: "paso2_unir", 3: "paso3_guardar",
         4: "paso4_aprobar", 5: "paso5_evaluar", 6: "paso6_operar"}
VARIABLE = "ATAJO_CODIGO"


def paso(n):
    carpeta = os.environ.get(VARIABLE, "base")
    if carpeta not in ("base", "solucion"):
        raise SystemExit(f"{VARIABLE}: base o solucion / base or solucion")
    return importlib.import_module(f"{carpeta}.{PASOS[n]}")
