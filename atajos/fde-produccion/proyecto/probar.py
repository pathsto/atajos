"""Corre las pruebas. / Runs the tests.

    python3 probar.py 3               tu código, paso 3 / your code, step 3
    python3 probar.py                 tu código, todos los pasos / your code, every step
    python3 probar.py --solucion      la solución de referencia / the reference solution
    python3 probar.py --huecos        comprueba que base/ esté sin completar (para el CI)
                                      checks that base/ is still unfilled (for CI)
"""

import argparse
import os
import sys
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from elegir import PASOS, VARIABLE  # noqa: E402


class Resultado(unittest.TextTestResult):
    """Un hueco sin completar no es una falla para leer: va en una lista aparte.
    EN: An unfilled gap isn't a failure to read through: it goes in a separate list."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.huecos, self.esperan = set(), set()

    def _hueco(self, prueba, err):
        if err is None or not issubclass(err[0], NotImplementedError):
            return False
        self.huecos.add(str(err[1]))
        self.esperan.add(getattr(prueba, "test_case", prueba).id())
        return True

    def addError(self, prueba, err):
        if not self._hueco(prueba, err):
            super().addError(prueba, err)

    def addSubTest(self, prueba, sub, err):
        if not self._hueco(sub, err):
            super().addSubTest(prueba, sub, err)

    def wasSuccessful(self):
        return super().wasSuccessful() and not self.huecos


def correr(nombres, detalle=1, salida=sys.stderr):
    suite = unittest.TestSuite(
        unittest.defaultTestLoader.discover(str(AQUI / "pruebas"), pattern=f"{n}.py", top_level_dir=str(AQUI / "pruebas"))
        for n in nombres)
    return unittest.TextTestRunner(stream=salida, verbosity=detalle, resultclass=Resultado).run(suite)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("paso", nargs="?", type=int, choices=list(PASOS))
    p.add_argument("--solucion", action="store_true")
    p.add_argument("--huecos", action="store_true")
    a = p.parse_args()
    # Sin --solucion siempre es tu código, aunque la variable haya quedado puesta en la terminal.
    os.environ[VARIABLE] = "solucion" if a.solucion else "base"

    if a.huecos:
        mal = []
        for n in PASOS:
            with open(os.devnull, "w") as nada:
                r = correr([f"test_paso{n}"], salida=nada)
            faltan = len(r.esperan)
            print(f"paso {n}: {faltan} pruebas esperan tu código / {faltan} tests waiting for your code")
            if not faltan:
                mal.append(n)
        return 1 if mal else 0

    r = correr([f"test_paso{a.paso}"] if a.paso else ["test_datos", *(f"test_paso{n}" for n in PASOS)])
    if r.huecos:
        print(f"\n{len(r.esperan)} pruebas esperan tu código / tests waiting for your code:")
        for h in sorted(r.huecos):
            print("  " + h)
    return 0 if r.wasSuccessful() and r.testsRun else 1


if __name__ == "__main__":
    sys.exit(main())
