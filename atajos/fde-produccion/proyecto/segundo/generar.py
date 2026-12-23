"""Datos del segundo caso: una biblioteca de herramientas ficticia. / Data for the second case.

    python3 segundo/generar.py

Todo es inventado. Usa solo random(), con semilla fija. / Everything is made up. Fixed seed.
"""

import csv
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

SEMILLA = 77
HERRAMIENTAS = ["taladro", "lijadora", "escalera", "amoladora", "soldadora", "hidrolavadora"]
HOY = "2026-11-16"
LOCAL = timedelta(hours=-3)
F = "%Y-%m-%d %H:%M"


def generar(semilla=SEMILLA):
    """Devuelve (prestamos, lecturas, recordatorios, verdad). verdad es lo que tiene que salir."""
    rng = random.Random(semilla)

    def entero(desde, hasta):
        return desde + int(rng.random() * (hasta - desde + 1))

    # Qué pasa con cada préstamo se decide acá. Las posiciones cambian con la semilla.
    destinos = (["devuelto"] * 16 + ["de noche"] * 3 + ["tarde"] * 4 + ["pendiente"] * 7
                + ["inferido"] + ["dudoso"] * 2 + ["corregido"] * 2 + ["mal leído"])
    for i in range(len(destinos) - 1, 0, -1):
        j = entero(0, i)
        destinos[i], destinos[j] = destinos[j], destinos[i]

    prestamos, hechos, verdad = [], [], {}
    corregidos = []
    for i, destino in enumerate(destinos):
        numero = f"T-{201 + i}"
        salida = datetime(2026, 11, 2) + timedelta(days=entero(0, 6))
        vence = salida + timedelta(days=7)
        # La soldadora y la hidrolavadora quedan para los casos sin número, así se sabe qué es posible.
        herramienta = {"inferido": "soldadora", "dudoso": "hidrolavadora"}.get(destino) or HERRAMIENTAS[entero(0, 3)]
        prestamos.append({"prestamo": numero, "socio": f"S-{entero(1, 40):02d}", "herramienta": herramienta,
                          "salida": salida.strftime("%d/%m/%Y"), "vence": vence.strftime("%d/%m/%Y")})
        devuelto = None
        if destino in ("devuelto", "inferido", "corregido"):
            devuelto = salida + timedelta(days=entero(1, 6), hours=entero(9, 19), minutes=entero(0, 59))
        elif destino == "de noche":  # el último día, después de las 21: en UTC ya es el día siguiente
            devuelto = vence + timedelta(hours=entero(21, 23), minutes=entero(0, 59))
        elif destino == "tarde":
            devuelto = min(vence + timedelta(days=entero(1, 3), hours=entero(9, 19), minutes=entero(0, 59)),
                           datetime(2026, 11, 15, 20, 0))
        if devuelto:
            hechos.append({"prestamo": None if destino == "inferido" else numero, "herramienta": herramienta, "local": devuelto})
            if destino == "corregido":
                corregidos.append(hechos[-1])
        estado = {"pendiente": "pendiente", "mal leído": "pendiente", "dudoso": "sin resolver"}.get(destino, "devuelto")
        verdad[numero] = {
            "estado": estado,
            "respaldo": None if estado != "devuelto" else ("inferido" if destino == "inferido" else "confirmado"),
            "devuelto": devuelto.strftime(F) if devuelto else None,
            "tarde": devuelto.date() > vence.date() if devuelto else None,
        }
    dudosos = [p for p, d in zip(prestamos, destinos) if d == "dudoso"]
    desde = max(datetime.strptime(p["salida"], "%d/%m/%Y") for p in dudosos)
    hechos.append({"prestamo": None, "herramienta": "hidrolavadora", "local": desde + timedelta(days=2, hours=11, minutes=5)})

    hechos.sort(key=lambda h: h["local"])
    lecturas = []
    for i, h in enumerate(hechos):
        base = {"lectura": f"L-{701 + i}", "revision": 1, "prestamo": h["prestamo"] or "", "herramienta": h["herramienta"],
                "momento": (h["local"] - LOCAL).strftime("%Y-%m-%dT%H:%MZ")}
        if h in corregidos:
            # La primera lectura le puso el número de otro préstamo. La revisión 2 lo corrige.
            otro = prestamos[destinos.index("mal leído")]["prestamo"] if h is corregidos[0] else ""
            mala, buena = {**base, "prestamo": otro}, {**base, "revision": 2}
            # Una de las dos correcciones llega antes que la lectura original.
            lecturas += [mala, buena] if h is corregidos[0] else [buena, mala]
        else:
            lecturas.append(base)
    for _ in range(3):  # reenvíos idénticos / identical resends
        i = entero(0, len(lecturas) - 1)
        lecturas.insert(min(i + entero(1, 3), len(lecturas)), dict(lecturas[i]))

    recordatorios, equivocados = [], []
    for p, destino in zip(prestamos, destinos):
        if destino in ("de noche", "tarde", "pendiente", "mal leído", "corregido"):
            dia = datetime.strptime(p["vence"], "%d/%m/%Y") + timedelta(days=1, hours=10, minutes=entero(0, 59))
            if dia.strftime(F) >= f"{HOY} 00:00":
                continue
            r = {"recordatorio": f"R-{301 + len(recordatorios)}", "prestamo": p["prestamo"], "enviado": dia.strftime(F)}
            recordatorios.append(r)
            devuelto = verdad[p["prestamo"]]["devuelto"]
            if devuelto and devuelto < r["enviado"]:
                equivocados.append(r["recordatorio"])

    i = entero(0, len(prestamos) - 1)
    filas = prestamos[:i + 1] + [dict(prestamos[i])] + prestamos[i + 1:]
    a_recordar = [p["prestamo"] for p in prestamos if verdad[p["prestamo"]]["estado"] == "pendiente"
                  and datetime.strptime(p["vence"], "%d/%m/%Y").strftime("%Y-%m-%d") < HOY]
    return filas, lecturas, recordatorios, {
        "prestamos": verdad, "a_recordar": a_recordar,
        "a_revisar": [n for n, v in verdad.items() if v["estado"] == "sin resolver"],
        "recordatorios_equivocados": equivocados}


def escribir(carpeta, filas, lecturas, recordatorios):
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre, cosas in (("prestamos.csv", filas), ("recordatorios.csv", recordatorios)):
        with open(carpeta / nombre, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, list(cosas[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(cosas)
    with open(carpeta / "buzon.jsonl", "w", encoding="utf-8", newline="\n") as f:
        f.writelines(json.dumps(l, ensure_ascii=False) + "\n" for l in lecturas)


if __name__ == "__main__":
    f, l, r, _ = generar()
    escribir(Path(__file__).parent / "datos", f, l, r)
    print(f"{len(f)} filas de préstamos, {len(l)} lecturas y {len(r)} recordatorios")
