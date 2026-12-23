"""Abre un caso de la eval: qué recibió el modelo, qué contestó y qué nota tuvo.
EN: Opens one eval case: what the model received, what it answered and how it scored.

    python3 caso.py M-40 --version v2               con tus pasos 1, 2 y 3 / with your steps 1, 2 and 3
    python3 caso.py M-40 --version v2 --solucion    con la solución / with the reference solution
"""

import argparse
import os

from comun.asistente import armar_prompt, situacion_del_mensaje
from comun.datos import leer_json, leer_jsonl
from comun.esquema import abrir
from comun.fake_modelo import FakeModel
from comun.importar import importar
from comun.juzgar import puntuar, que_afirma
from comun.textos import nombre, t
from elegir import VARIABLE, paso


def main():
    casos = {c["mensaje"]: c for c in leer_json("casos/eval.json")}
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mensaje", choices=list(casos), metavar="mensaje")
    p.add_argument("--version", choices=("v1", "v2"), default="v1")
    p.add_argument("--solucion", action="store_true")
    p.add_argument("--en", action="store_true")
    a = p.parse_args()
    os.environ[VARIABLE] = "solucion" if a.solucion else "base"

    con, caso = abrir(), casos[a.mensaje]
    try:
        importar(con, paso(1), paso(2), paso(3))
    except NotImplementedError as e:
        raise SystemExit(str(e))
    mensaje = next(m for m in leer_jsonl("mensajes.jsonl") if m["mensaje"] == a.mensaje)
    prompt = armar_prompt(mensaje, situacion_del_mensaje(con, mensaje), a.version)
    texto = FakeModel(a.version).responder(prompt, a.mensaje)["texto"]
    print(t("LO QUE RECIBIÓ", "WHAT IT RECEIVED"))
    print(t("  instrucciones: ", "  instructions: ") + prompt["instrucciones"])
    print(t("  datos:         ", "  data:         ") + ", ".join(f"{c}={v}" for c, v in prompt["datos"].items()))
    print(t("  mensaje:       ", "  message:      ") + prompt["mensaje_del_cliente"])
    print(t(f"LO QUE CONTESTÓ {a.version}", f"WHAT {a.version} ANSWERED"))
    print("  " + texto)
    print(t("LA NOTA", "THE SCORE"))
    print(t("  esperado: ", "  expected: ") + nombre(caso["esperado"]) + "".join(f" + «{x}»" for x in caso["debe_incluir"]))
    print(t("  afirma:   ", "  claims:   ") + nombre(que_afirma(texto)))
    print(t("  nota:     ", "  score:    ") + nombre(puntuar(caso, texto)))


if __name__ == "__main__":
    main()
