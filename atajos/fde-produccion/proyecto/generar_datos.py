"""Arma los tres archivos de datos/. Todo es ficticio: personas, teléfonos, pedidos y mensajes.
EN: Builds the three files in datos/. Everything is fictional: people, phones, orders and messages.

    python3 generar_datos.py

La semilla está fija y solo se usa random(): la documentación de Python promete que esa función
repite la misma secuencia entre versiones. De choice() o shuffle() no lo promete.
EN: Fixed seed, and only random() is used: Python's docs promise that it repeats its sequence
across versions. They don't promise that for choice() or shuffle().
"""

import csv
import json
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

SEMILLA = 2026
DIAS = ["2026-10-05", "2026-10-06", "2026-10-07", "2026-10-08", "2026-10-09"]
POR_DIA = 12
COLUMNAS = ["pedido", "cliente", "nombre", "telefono", "fecha", "zona", "bidones"]

# Los casos raros se eligen a mano, para saber qué tiene que salir. El resto es relleno.
# EN: Odd cases are chosen by hand, so we know what should come out. The rest is filler.
SIN_AVISO = {"P-311", "P-327", "P-336", "P-339", "P-355"}
AUSENTE = {"P-306", "P-314", "P-320", "P-344", "P-350", "P-357"}
SIN_NUMERO = {"P-323"}                  # un solo pedido posible / only one possible order
MISMO_CLIENTE = ("P-333", "P-334")      # dos pedidos posibles / two possible orders
VOLVIO = "P-341"                        # ausente 09:20, entregado 15:30, avisos en otro orden
FILAS_REPETIDAS = ["P-304", "P-318", "P-349"]
SIN_BIDONES = {"P-315", "P-342"}
SIN_ZONA = {"P-329"}
AVISOS_REPETIDOS = ["P-302", "P-306", "P-319", "P-330"]

# pedido: (hora del aviso, hora del reclamo, minutos hasta la respuesta, texto)
RECLAMOS = {
    "P-303": ("10:05", "11:40", 60, "Hola, ¿pasaron hoy? No estuve en toda la mañana"),
    "P-306": ("09:50", "12:15", 125, "Estuve en casa y nadie tocó timbre. ¿Qué pasó con mi pedido?"),
    "P-309": ("11:30", "15:10", 41, "¿A qué hora dejaron los bidones? El portero no me sabe decir"),
    "P-311": (None, "17:05", 155, "Sigo esperando el pedido de hoy"),
    "P-317": ("12:20", "13:05", 35, "Vi unos bidones en la puerta, ¿son los míos?"),
    "P-320": ("10:40", "14:30", 94, "No llegó nada. Llamame al 000-555-0199, que es el de mi trabajo"),
    "P-323": ("11:20", "16:00", 110, "Buenas, ¿el pedido de hoy salió?"),
    "P-327": (None, "15:45", 190, "¿Vienen hoy o no vienen?"),
    "P-330": ("09:35", "10:20", 22, "¿Ya pasaron? Recién me levanto"),
    "P-333": ("11:00", "13:30", 140, "Pedí dos veces para hoy y no entiendo qué llegó"),
    "P-339": (None, "16:20", 85, "Me dijeron que venían a la tarde y no apareció nadie"),
    "P-341": ("15:30", "16:10", 72, "A la mañana no me encontraron. ¿Volvieron?"),
    "P-344": ("13:15", "15:00", 78, "¿Por qué no me dejaron el pedido?"),
    "P-352": ("10:55", "11:25", 48, "¿Me confirman si ya entregaron?"),
    "P-355": (None, "18:40", None, "Hola, todavía no llegó mi pedido"),
    "P-357": ("14:05", "14:50", 240, "¿Pasó el repartidor? No escuché el timbre"),
}
OTROS = {
    "pedido": ["Quiero dos bidones para mañana", "Sumame un bidón al pedido de siempre",
               "¿Me anotás tres para el viernes?", "Necesito uno más para esta semana"],
    "consulta": ["¿Cuánto sale el bidón?", "¿Hasta qué hora reparten?", "¿Pasan los sábados?"],
}


def entero(rng, desde, hasta):
    """Un entero entre desde y hasta, los dos incluidos. / An integer in the range, both ends included."""
    return desde + int(rng.random() * (hasta - desde + 1))


def telefono(cliente):
    return "000-555-01" + cliente[2:]


def armar_pedidos(rng):
    pedidos = []
    for d, dia in enumerate(DIAS):
        # Doce clientes distintos por día, salvo el que pidió dos veces.
        bolsa = [f"C-{n:02d}" for n in range(1, 31)]
        for i in range(POR_DIA):
            numero = f"P-{301 + d * POR_DIA + i}"
            cliente = pedidos[-1]["cliente"] if numero == MISMO_CLIENTE[1] else bolsa.pop(entero(rng, 0, len(bolsa) - 1))
            bidones = entero(rng, 1, 4)
            pedidos.append({
                "pedido": numero, "cliente": cliente, "nombre": f"Persona Inventada {cliente[2:]}",
                "telefono": telefono(cliente), "dia": dia,
                "zona": "" if numero in SIN_ZONA else ["Norte", "Centro", "Sur"][entero(rng, 0, 2)],
                "bidones": "" if numero in SIN_BIDONES else str(bidones),
            })
    return pedidos


def armar_avisos(rng, pedidos):
    hechos = []
    for p in pedidos:
        n = p["pedido"]
        hora = f"{entero(rng, 9, 16):02d}:{entero(rng, 0, 59):02d}"
        if n in SIN_AVISO or n == MISMO_CLIENTE[1]:
            continue
        if n in RECLAMOS:
            hora = RECLAMOS[n][0]
        if n == VOLVIO:
            hechos.append({"p": n, "cliente": p["cliente"], "momento": f"{p['dia']} 09:20", "estado": "ausente"})
        hechos.append({"p": n, "cliente": p["cliente"], "momento": f"{p['dia']} {hora}",
                       "estado": "ausente" if n in AUSENTE else "entregado"})
    hechos.sort(key=lambda h: (h["momento"], h["p"]))
    for i, h in enumerate(hechos):
        h["evento"] = f"E-{501 + i}"
    # El aviso de las 09:20 llega justo después del de las 15:30. / The 09:20 notice arrives late.
    tarde = next(h for h in hechos if h["p"] == VOLVIO and h["estado"] == "ausente")
    hechos.remove(tarde)
    hechos.insert(1 + next(i for i, h in enumerate(hechos) if h["p"] == VOLVIO), tarde)
    for n in AVISOS_REPETIDOS:
        i = next(i for i, h in enumerate(hechos) if h["p"] == n)
        hechos.insert(min(i + entero(rng, 1, 4), len(hechos)), hechos[i])
    avisos = []
    for h in hechos:
        dia, hora = h["momento"].split()
        anio, mes, d = dia.split("-")
        sin_numero = h["p"] in SIN_NUMERO or h["p"] == MISMO_CLIENTE[0]
        avisos.append({"evento": h["evento"], "pedido": "" if sin_numero else h["p"], "cliente": h["cliente"],
                       "fecha": f"{mes}/{d}/{anio}", "hora": hora, "estado": h["estado"]})
    return avisos


def armar_mensajes(rng, pedidos):
    formato = "%Y-%m-%d %H:%M"
    mensajes = []
    por_numero = {p["pedido"]: p for p in pedidos}

    def sumar(tipo, tel, recibido, minutos, texto):
        respondido = None
        if minutos is not None:
            respondido = (datetime.strptime(recibido, formato) + timedelta(minutes=minutos)).strftime(formato)
        mensajes.append({"telefono": tel, "recibido": recibido, "respondido": respondido, "tipo": tipo, "texto": texto})

    for n, (_, hora, minutos, texto) in RECLAMOS.items():
        sumar("reclamo", por_numero[n]["telefono"], f"{por_numero[n]['dia']} {hora}", minutos, texto)
    for tipo, cuantos in (("pedido", 14), ("consulta", 10)):
        for i in range(cuantos):
            recibido = f"{DIAS[entero(rng, 0, 4)]} {entero(rng, 9, 17):02d}:{entero(rng, 0, 59):02d}"
            sumar(tipo, telefono(f"C-{entero(rng, 1, 30):02d}"), recibido, entero(rng, 3, 40), OTROS[tipo][i % len(OTROS[tipo])])
    mensajes.sort(key=lambda m: (m["recibido"], m["telefono"]))
    return [{"mensaje": f"M-{i + 1:02d}", **m} for i, m in enumerate(mensajes)]


def generar(carpeta):
    rng = random.Random(SEMILLA)
    pedidos = armar_pedidos(rng)
    avisos = armar_avisos(rng, pedidos)
    mensajes = armar_mensajes(rng, pedidos)

    filas = []
    for p in pedidos:
        anio, mes, dia = p["dia"].split("-")
        filas.append({**{c: p.get(c) for c in COLUMNAS}, "fecha": f"{dia}/{mes}/{anio}"})
    for n in FILAS_REPETIDAS:
        i = next(i for i, f in enumerate(filas) if f["pedido"] == n)
        filas.insert(min(i + 3, len(filas)), dict(filas[i]))

    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    with open(carpeta / "pedidos.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    for nombre, cosas in (("avisos.jsonl", avisos), ("mensajes.jsonl", mensajes)):
        with open(carpeta / nombre, "w", encoding="utf-8", newline="\n") as f:
            f.writelines(json.dumps(c, ensure_ascii=False) + "\n" for c in cosas)
    return filas, avisos, mensajes


if __name__ == "__main__":
    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "datos"
    f, a, m = generar(destino)
    print(f"{len(f)} filas de pedidos, {len(a)} avisos y {len(m)} mensajes en {destino.name}/")
