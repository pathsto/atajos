"""Muestra lo que produce cada paso. / Shows what each step produces.

    python3 ver.py 2                  con tu código / with your code
    python3 ver.py 2 --solucion       con la solución de referencia / with the reference solution
    python3 ver.py 2 --en             textos en inglés / on-screen text in English
"""

import argparse
import json
import os
from collections import Counter

from comun.asistente import armar_prompt, situacion_del_mensaje
from comun.datos import avisos_normalizados, leer_csv, leer_json, leer_jsonl, pedidos_normalizados
from comun.esquema import abrir, filas
from comun.fake_modelo import FakeModel
from comun.importar import importar
from comun.juzgar import puntuar
from comun.textos import nombre, numero, t
from elegir import PASOS, VARIABLE, paso

# Precios inventados, en pesos por millón de tokens. / Made-up prices, in pesos per million tokens.
PRECIO_ENTRADA, PRECIO_SALIDA = 4_000, 20_000


def base_lista():
    con = abrir()
    importar(con, paso(1), paso(2), paso(3))
    return con


def reclamos():
    return [m for m in leer_jsonl("mensajes.jsonl") if m["tipo"] == "reclamo"]


def ver1():
    p1, planilla, avisos = paso(1), leer_csv("pedidos.csv"), leer_jsonl("avisos.jsonl")
    distintos = len({f["pedido"] for f in planilla})
    eventos = len({a["evento"] for a in avisos})
    print(t("PLANILLA", "SPREADSHEET"))
    print(t(f"  {len(planilla)} filas, {distintos} pedidos distintos, {len(planilla) - distintos} filas repetidas",
            f"  {len(planilla)} rows, {distintos} distinct orders, {len(planilla) - distintos} repeated rows"))
    sin = {c: len({f["pedido"] for f in planilla if not f[c]}) for c in ("bidones", "zona")}
    print(t(f"  sin bidones: {sin['bidones']}   sin zona: {sin['zona']}",
            f"  no jug count: {sin['bidones']}   no zone: {sin['zona']}"))
    print(f"  {planilla[0]['fecha']} -> {p1.fecha_planilla(planilla[0]['fecha'])}")
    print(t("AVISOS DE LA APP", "APP NOTICES"))
    print(t(f"  {len(avisos)} avisos, {eventos} eventos distintos, {len(avisos) - eventos} repetidos",
            f"  {len(avisos)} notices, {eventos} distinct events, {len(avisos) - eventos} repeated"))
    print(t(f"  sin número de pedido: {sum(not a['pedido'] for a in avisos)}",
            f"  no order number: {sum(not a['pedido'] for a in avisos)}"))
    print(f"  {avisos[0]['fecha']} -> {p1.fecha_app(avisos[0]['fecha'])}")
    print(t("MENSAJES           cantidad  mediana (min)  sin respuesta", "MESSAGES              count   median (min)     unanswered"))
    mensajes = leer_jsonl("mensajes.jsonl")
    for tipo in ("reclamo", "pedido", "consulta"):
        mediana, sin_respuesta = p1.espera(mensajes, tipo)
        print(f"  {nombre(tipo):<16} {sum(m['tipo'] == tipo for m in mensajes):>8} {numero(mediana):>14} {sin_respuesta:>14}")


def ver2():
    unido = unidos()
    print(t("PEDIDOS SEGÚN SU RESPALDO", "ORDERS BY BACKING"))
    for (respaldo, estado), n in sorted(Counter((s["respaldo"], s["estado"]) for s in unido.values()).items()):
        print(f"  {nombre(respaldo):<13} {nombre(estado):<14} {n:>3}")
    print(t("LOS QUE HAY QUE MIRAR", "ONES TO LOOK AT"))
    for s in unido.values():
        if s["respaldo"] != "confirmado":
            print(f"  {s['pedido']}  {nombre(s['respaldo']):<13} {nombre(s['estado']):<14} {s['evento'] or '-':<6} {s['momento'] or '-'}")


def unidos():
    """Solo los pasos 1 y 2. / Steps 1 and 2 only."""
    p1, p2 = paso(1), paso(2)
    pedidos = p2.sin_repetir(pedidos_normalizados(p1), "pedido")
    avisos = p2.sin_repetir(avisos_normalizados(p1), "evento")
    return {s["pedido"]: s for s in p2.unir(pedidos, avisos)}


def ver3():
    con, antes = abrir(), None
    tablas = ("pedidos", "eventos", "visitas_a_pagar", "situacion")
    for vuelta in (1, 2):
        r = importar(con, paso(1), paso(2), paso(3))
        print(t(f"CORRIDA {vuelta}: {r['nuevos']} avisos nuevos, {r['repetidos']} repetidos",
                f"RUN {vuelta}: {r['nuevos']} new notices, {r['repetidos']} repeated"))
        ahora = {tabla: filas(con, tabla) for tabla in tablas}
        for tabla in tablas:
            print(f"  {tabla:<16} {len(ahora[tabla]):>3}")
        if antes is not None:
            print(t("  ¿Quedó todo igual? ", "  Is everything the same? ") + (t("sí", "yes") if antes == ahora else "NO"))
        antes = ahora
    cuenta = Counter(situacion_del_mensaje(con, m)["respaldo"] for m in reclamos())
    print(t(f"RECLAMOS: {sum(cuenta.values())}", f"COMPLAINTS: {sum(cuenta.values())}"))
    for respaldo in ("confirmado", "inferido", "sin resolver"):
        print(f"  {nombre(respaldo):<16} {cuenta[respaldo]:>3}")


def ver4():
    p4, con = paso(4), base_lista()
    m = next(m for m in reclamos() if m["mensaje"] == "M-17")
    s = situacion_del_mensaje(con, m)
    texto = FakeModel("v1").responder(armar_prompt(m, s), m["mensaje"])["texto"]
    with con:
        con.execute("INSERT INTO borradores (id, mensaje, pedido, texto) VALUES (1, ?, ?, ?)", (m["mensaje"], s["pedido"], texto))
    print(f"{m['mensaje']} · {s['pedido']} · {nombre(s['estado'])}, {nombre(s['respaldo'])} · {s['momento']}")
    print("  " + texto)

    def intentar():
        antes = len(filas(con, "enviados"))
        try:
            p4.enviar(con, 1)
            print(t("  enviar -> salió", "  send -> it went out") if len(filas(con, "enviados")) > antes
                  else t("  enviar -> ya estaba enviado", "  send -> already sent"))
        except p4.SinAprobar:
            print(t("  enviar -> FRENADO: nadie lo aprobó", "  send -> STOPPED: nobody approved it"))

    intentar()
    p4.aprobar(con, 1, "Olga")
    print(t("  Olga aprueba", "  Olga approves"))
    p4.editar(con, 1, texto + " Mañana pasamos a la tarde.")
    print(t("  alguien agrega una frase", "  someone adds a sentence"))
    intentar()
    p4.aprobar(con, 1, "Olga")
    print(t("  Olga aprueba el texto nuevo", "  Olga approves the new text"))
    intentar()
    intentar()
    print(t(f"  mensajes en enviados: {len(filas(con, 'enviados'))}", f"  messages in enviados (sent): {len(filas(con, 'enviados'))}"))


def ver5():
    p5, casos, guardadas = paso(5), leer_json("casos/eval.json"), leer_json("casos/respuestas.json")
    textos = {v: {m: r["texto"] for m, r in guardadas[v].items()} for v in ("v1", "v2")}
    r = {v: p5.evaluar(casos, textos[v]) for v in textos}
    print(t("GRUPO            casos    v1    v2", "GROUP            cases    v1    v2"))
    for grupo in dict.fromkeys(c["grupo"] for c in casos):
        del_grupo = [c for c in casos if c["grupo"] == grupo]
        bien = [p5.evaluar(del_grupo, textos[v])["aciertos"] for v in ("v1", "v2")]
        print(f"  {nombre(grupo):<14} {len(del_grupo):>5} {bien[0]:>5} {bien[1]:>5}")
    print(f"  {'total':<14} {len(casos):>5} {r['v1']['aciertos']:>5} {r['v2']['aciertos']:>5}")
    print(t("  fallas graves  ", "  serious        ") + f"      {len(r['v1']['graves']):>5} {len(r['v2']['graves']):>5}")
    print(t("CASOS QUE CAMBIARON", "CASES THAT CHANGED"))
    for c in casos:
        antes, despues = (puntuar(c, textos[v][c["mensaje"]]) for v in ("v1", "v2"))
        if antes != despues:
            print(f"  {c['mensaje']}  {nombre(antes)} -> {nombre(despues)}")
    for m in r["v2"]["graves"]:
        print(f"{m} v2: {textos['v2'][m]}")
    print(t("¿v2 reemplaza a v1? ", "Does v2 replace v1? ") + (t("sí", "yes") if p5.sale(r["v1"], r["v2"]) else "NO"))


def ver6():
    p6, con = paso(6), base_lista()
    for titulo, modelo in ((t("SEMANA NORMAL", "NORMAL WEEK"), FakeModel("v1")),
                           (t("MODELO CAÍDO", "MODEL DOWN"), FakeModel("v1", caido=True))):
        registro = []
        # La semana es simulada: se supone que la llamada se hace cuando llega el mensaje.
        # EN: The week is simulated: the call is assumed to happen when the message comes in.
        for m in reclamos():
            s = situacion_del_mensaje(con, m)
            r = p6.pedir_borrador(modelo, armar_prompt(m, s, modelo.version), m["mensaje"])
            registro.append(p6.linea_de_registro({**m, **r, "momento": m["recibido"], "pedido": s["pedido"], "version": modelo.version}))
        print(titulo)
        for resultado, n in Counter(l["resultado"] for l in registro).items():
            print(f"  {nombre(resultado):<14} {n:>3}")
        if modelo.caido:
            s = situacion_del_mensaje(con, reclamos()[0])
            print(t("  Lo que ve la oficina: ", "  What the office sees: ") + f"{s['pedido']}, {nombre(s['estado'])}, {s['momento']}")
            continue
        total = p6.costo(registro, PRECIO_ENTRADA, PRECIO_SALIDA)
        pedidos = con.execute("SELECT COUNT(*) FROM pedidos").fetchone()[0]
        atendidos = len({l["mensaje"] for l in registro})
        print(t(f"  costo: {numero(total)} pesos; {numero(total / atendidos)} por reclamo; {numero(total / pedidos)} por pedido",
                f"  cost: {numero(total)} pesos; {numero(total / atendidos)} per complaint; {numero(total / pedidos)} per order"))
        print(t("  una línea del registro:", "  one log line:"))
        print("  " + json.dumps(next(l for l in registro if l["mensaje"] == "M-17"), ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("paso", type=int, choices=list(PASOS))
    p.add_argument("--solucion", action="store_true")
    p.add_argument("--en", action="store_true")
    a = p.parse_args()
    os.environ[VARIABLE] = "solucion" if a.solucion else "base"
    try:
        globals()[f"ver{a.paso}"]()
    except NotImplementedError as e:
        raise SystemExit(str(e))


if __name__ == "__main__":
    main()
