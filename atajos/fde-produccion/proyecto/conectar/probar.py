"""Comprueba tu consulta.py. / Checks your consulta.py.

    python3 conectar/probar.py               tu código / your code
    python3 conectar/probar.py --solucion    la solución de referencia / the reference solution
"""

import sqlite3
import sys
import unittest

from servidor import base_de_solo_lectura, buscar


class Consulta(unittest.TestCase):
    def setUp(self):
        self.con = base_de_solo_lectura()
        self.addCleanup(self.con.close)

    def test_su_pedido(self):
        self.assertEqual(buscar(self.con, "P-320", "C-03"),
                         {"pedido": "P-320", "estado": "ausente", "respaldo": "confirmado", "momento": "2026-10-06 10:40"})

    def test_otro_cliente_con_su_pedido(self):
        self.assertEqual(buscar(self.con, "P-301", "C-04")["pedido"], "P-301")

    def test_el_pedido_de_otra_persona_no_sale(self):
        self.assertIsNone(buscar(self.con, "P-301", "C-03"))

    def test_sin_cliente_no_sale_nada(self):
        self.assertIsNone(buscar(self.con, "P-320", ""))

    def test_un_pedido_que_no_existe(self):
        self.assertIsNone(buscar(self.con, "P-999", "C-03"))

    def test_la_base_no_acepta_escrituras(self):
        with self.assertRaises(sqlite3.OperationalError):
            self.con.execute("DELETE FROM pedidos")


if __name__ == "__main__":
    unittest.main(argv=sys.argv[:1])
