"""Una solución posible del segundo caso. Mirala después de intentar la tuya.
EN: One possible solution to the second case. Look at it after trying yours.
"""

import csv
import json
from datetime import datetime, timedelta
from pathlib import Path


def dia(texto):
    return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")


def hora_local(momento):
    """El buzón anota en UTC y el barrio está siempre tres horas atrás. / The box logs in UTC; local is UTC-3."""
    return (datetime.strptime(momento, "%Y-%m-%dT%H:%MZ") - timedelta(hours=3)).strftime("%Y-%m-%d %H:%M")


def leer(carpeta):
    carpeta = Path(carpeta)

    def tabla(nombre):
        with open(carpeta / nombre, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    prestamos = {}
    for p in tabla("prestamos.csv"):
        if prestamos.setdefault(p["prestamo"], p) != p:
            raise ValueError(f"{p['prestamo']} aparece con datos distintos / appears with different data")

    # De cada lectura vale la revisión más alta, llegue cuando llegue.
    # EN: For each reading the highest revision counts, whenever it arrives.
    lecturas = {}
    with open(carpeta / "buzon.jsonl", encoding="utf-8") as f:
        for linea in f:
            l = json.loads(linea)
            if l["lectura"] not in lecturas or l["revision"] > lecturas[l["lectura"]]["revision"]:
                lecturas[l["lectura"]] = l
    return prestamos, list(lecturas.values()), tabla("recordatorios.csv")


def resolver(carpeta, hoy):
    prestamos, lecturas, recordatorios = leer(carpeta)
    salida = {n: {"estado": "pendiente", "respaldo": None, "devuelto": None, "tarde": None} for n in prestamos}

    def devolver(n, momento, respaldo):
        salida[n] = {"estado": "devuelto", "respaldo": respaldo, "devuelto": momento,
                     "tarde": momento[:10] > dia(prestamos[n]["vence"])}

    for l in lecturas:
        if l["prestamo"]:
            devolver(l["prestamo"], hora_local(l["momento"]), "confirmado")
    for l in lecturas:
        if l["prestamo"]:
            continue
        momento = hora_local(l["momento"])
        posibles = [n for n, p in prestamos.items() if p["herramienta"] == l["herramienta"]
                    and dia(p["salida"]) <= momento[:10] and salida[n]["respaldo"] != "confirmado"]
        if len(posibles) == 1:
            devolver(posibles[0], momento, "inferido")
        else:
            for n in posibles:
                salida[n]["estado"] = "sin resolver"

    return {
        "prestamos": salida,
        "a_recordar": [n for n, s in salida.items() if s["estado"] == "pendiente" and dia(prestamos[n]["vence"]) < hoy],
        "a_revisar": [n for n, s in salida.items() if s["estado"] == "sin resolver"],
        "recordatorios_equivocados": [r["recordatorio"] for r in recordatorios
                                      if salida[r["prestamo"]]["respaldo"] == "confirmado"
                                      and salida[r["prestamo"]]["devuelto"] < r["enviado"]],
    }
