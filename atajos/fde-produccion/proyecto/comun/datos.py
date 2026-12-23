"""Lee los archivos de datos/ y los pasa a una sola forma. / Reads datos/ and gives it one shape."""

import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"


def leer_csv(nombre):
    with open(DATOS / nombre, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def leer_jsonl(nombre):
    with open(DATOS / nombre, encoding="utf-8") as f:
        return [json.loads(linea) for linea in f if linea.strip()]


def leer_json(ruta):
    return json.loads((RAIZ / ruta).read_text(encoding="utf-8"))


def pedidos_normalizados(paso1):
    """Las filas de la planilla, con la fecha en año-mes-día y None donde no hay dato.
    EN: Spreadsheet rows, with year-month-day dates and None where a value is missing."""
    salida = []
    for f in leer_csv("pedidos.csv"):
        salida.append({**f, "fecha": paso1.fecha_planilla(f["fecha"]), "zona": f["zona"] or None,
                       "bidones": int(f["bidones"]) if f["bidones"] else None})
    return salida


def avisos_normalizados(paso1):
    """Los avisos en el orden en que llegaron, con el momento del hecho («2026-10-05 10:05»).
    EN: Notices in order of arrival, with the time each thing happened."""
    return [{"evento": a["evento"], "pedido": a["pedido"] or None, "cliente": a["cliente"],
             "momento": f"{paso1.fecha_app(a['fecha'])} {a['hora']}", "estado": a["estado"]}
            for a in leer_jsonl("avisos.jsonl")]
