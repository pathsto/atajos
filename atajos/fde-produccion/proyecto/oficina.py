"""El asistente completo, en la terminal. Vos hacés de oficina. / The whole assistant. You play the office.

    python3 oficina.py --persona Olga                 con tu código / with your code
    python3 oficina.py --persona Olga --solucion      con la solución / with the reference solution
    python3 oficina.py --persona Olga --modelo-caido  el fake model no contesta / the fake model is down
    python3 oficina.py --reiniciar                     borra la base y el registro / deletes database and log
    Sumá --en para verlo en inglés. / Add --en for English.

Guarda en mi-salida/: soderia.db y registro.jsonl. «Enviar» solo escribe en una tabla.
EN: Saves to mi-salida/: soderia.db and registro.jsonl. "Sending" only writes to a table.
"""

import argparse
import json
import os
import sys
from datetime import datetime

from comun.asistente import armar_prompt, situacion_del_mensaje
from comun.datos import RAIZ, leer_jsonl
from comun.esquema import abrir
from comun.fake_modelo import FakeModel
from comun.importar import importar
from comun.textos import nombre, t
from elegir import VARIABLE, paso

SALIDA = RAIZ / "mi-salida"
BASE, REGISTRO = SALIDA / "soderia.db", SALIDA / "registro.jsonl"


def preguntar(texto):
    try:
        respuesta = input(texto).strip()
    except EOFError:
        respuesta = "q"
    if not sys.stdin.isatty():
        print(respuesta)
    return respuesta


def anotar(datos):
    with open(REGISTRO, "a", encoding="utf-8") as f:
        f.write(json.dumps(paso(6).linea_de_registro(datos), ensure_ascii=False) + "\n")


def borrador_de(con, mensaje, situacion, modelo):
    """El borrador que ya estaba, o uno nuevo. None si el modelo no contestó."""
    fila = con.execute("SELECT id, texto FROM borradores WHERE mensaje = ?", (mensaje["mensaje"],)).fetchone()
    if fila:
        return fila["id"], fila["texto"]
    r = paso(6).pedir_borrador(modelo, armar_prompt(mensaje, situacion, modelo.version), mensaje["mensaje"])
    # Se pasa todo a propósito: linea_de_registro decide qué queda.
    # EN: Everything is passed on purpose: linea_de_registro decides what stays.
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")
    anotar({**mensaje, **r, "momento": ahora, "pedido": situacion["pedido"], "version": modelo.version})
    return (crear(con, mensaje, situacion, r["texto"]), r["texto"]) if r["texto"] else (None, None)


def crear(con, mensaje, situacion, texto):
    with con:
        return con.execute("INSERT INTO borradores (mensaje, pedido, texto) VALUES (?, ?, ?)",
                           (mensaje["mensaje"], situacion["pedido"], texto)).lastrowid


def atender(con, mensaje, modelo, persona):
    """Muestra un reclamo y hace lo que diga la persona. Devuelve False si quiere salir."""
    p4 = paso(4)
    s = situacion_del_mensaje(con, mensaje)
    print(f"\n{mensaje['mensaje']} · {mensaje['recibido']} · {s['pedido'] or t('varios pedidos', 'several orders')}")
    print(t("  Cliente:  ", "  Customer: ") + mensaje["texto"])
    print(t("  Estado:   ", "  Status:   ") + ", ".join(x for x in (nombre(s["estado"]), nombre(s["respaldo"]), s["momento"]) if x))
    borrador, texto = borrador_de(con, mensaje, s, modelo)
    print(t("  Borrador: ", "  Draft:    ") + (texto or t("no hay, el modelo no respondió. Escribilo vos.",
                                                         "none, the model didn't answer. Write it yourself.")))
    while True:
        opciones = t("  [a]probar y enviar, ", "  [a]pprove and send, ") if borrador else "  "
        r = preguntar(opciones + t("[e]scribir otro, [s]altear, [q] salir: ", "write [e]dited text, [s]kip, [q]uit: ")).lower()
        if r == "q":
            return False
        if r == "s":
            return True
        if r == "a" and borrador:
            p4.aprobar(con, borrador, persona)
            p4.enviar(con, borrador)
            print(t(f"  Enviado. Aprobó {persona}.", f"  Sent. Approved by {persona}."))
            return True
        if r == "e":
            nuevo = preguntar(t("  Texto: ", "  Text: "))
            if nuevo:
                if borrador:
                    p4.editar(con, borrador, nuevo)
                else:
                    borrador = crear(con, mensaje, s, nuevo)
                print(t("  Guardado. Falta aprobarlo.", "  Saved. It still needs approval."))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--persona", default="")
    p.add_argument("--solucion", action="store_true")
    p.add_argument("--modelo-caido", action="store_true")
    p.add_argument("--reiniciar", action="store_true")
    p.add_argument("--en", action="store_true")
    a = p.parse_args()
    os.environ[VARIABLE] = "solucion" if a.solucion else "base"
    if a.reiniciar:
        for archivo in (BASE, REGISTRO):
            archivo.unlink(missing_ok=True)
        print(t("Listo: base y registro borrados.", "Done: database and log deleted."))
        return
    if not a.persona.strip():
        raise SystemExit(t("Falta --persona: alguien tiene que firmar cada envío.",
                           "Missing --persona: someone has to sign off on every message."))
    SALIDA.mkdir(exist_ok=True)
    con = abrir(BASE)
    try:
        r = importar(con, paso(1), paso(2), paso(3))
        print(t(f"Avisos nuevos: {r['nuevos']}, repetidos: {r['repetidos']}", f"New notices: {r['nuevos']}, repeated: {r['repetidos']}"))
        listos = {f[0] for f in con.execute("SELECT mensaje FROM borradores JOIN enviados ON borrador = id")}
        pendientes = [m for m in leer_jsonl("mensajes.jsonl") if m["tipo"] == "reclamo" and m["mensaje"] not in listos]
        print(t(f"Reclamos pendientes: {len(pendientes)}", f"Pending complaints: {len(pendientes)}"))
        modelo = FakeModel("v1", caido=a.modelo_caido)
        for m in pendientes:
            if not atender(con, m, modelo, a.persona):
                break
        enviados = con.execute("SELECT COUNT(*) FROM enviados").fetchone()[0]
        print(t(f"\nEnviados en total: {enviados}", f"\nSent in total: {enviados}"))
    except NotImplementedError as e:
        raise SystemExit(str(e))
    finally:
        con.close()


if __name__ == "__main__":
    main()
