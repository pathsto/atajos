"""Los datos de datos/ son los que arma generar_datos.py. / datos/ is what generar_datos.py builds."""

import tempfile
import unittest
from pathlib import Path

import generar_datos
from comun.datos import DATOS


class Datos(unittest.TestCase):
    def test_la_semilla_da_los_mismos_archivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            generar_datos.generar(carpeta)
            for nombre in ("pedidos.csv", "avisos.jsonl", "mensajes.jsonl"):
                with self.subTest(nombre=nombre):
                    self.assertEqual((Path(carpeta) / nombre).read_bytes(), (DATOS / nombre).read_bytes())

    def test_ningun_aviso_es_posterior_al_reclamo(self):
        for n, (aviso, reclamo, _, _) in generar_datos.RECLAMOS.items():
            self.assertTrue(aviso is None or aviso < reclamo, n)


if __name__ == "__main__":
    unittest.main()
