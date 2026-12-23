import os
import sqlite3
import tempfile
import unittest

from comun.esquema import abrir, filas
from elegir import paso


class Paso4(unittest.TestCase):
    def setUp(self):
        self.p = paso(4)
        self.con = abrir()
        self.addCleanup(self.con.close)
        with self.con:
            self.con.executemany("INSERT INTO borradores (id, mensaje, pedido, texto) VALUES (?, ?, ?, ?)",
                                 [(1, "M-01", "P-1", "Primer texto"), (2, "M-02", "P-2", "Otro texto")])

    def test_sin_aprobar_no_sale(self):
        with self.assertRaises(self.p.SinAprobar):
            self.p.enviar(self.con, 1)
        self.assertEqual(filas(self.con, "enviados"), [])

    def test_aprobar_uno_no_aprueba_el_otro(self):
        self.p.aprobar(self.con, 1, "Olga")
        self.p.enviar(self.con, 1)
        with self.assertRaises(self.p.SinAprobar):
            self.p.enviar(self.con, 2)
        self.assertEqual(filas(self.con, "enviados"), [(1, "Primer texto", "Olga")])

    def test_editar_tira_la_aprobacion(self):
        self.p.aprobar(self.con, 1, "Olga")
        self.p.editar(self.con, 1, "Texto cambiado")
        with self.assertRaises(self.p.SinAprobar):
            self.p.enviar(self.con, 1)
        self.p.aprobar(self.con, 1, "Olga")
        self.p.enviar(self.con, 1)
        self.assertEqual(filas(self.con, "enviados"), [(1, "Texto cambiado", "Olga")])

    def test_enviar_dos_veces_deja_un_envio(self):
        self.p.aprobar(self.con, 1, "Olga")
        self.p.enviar(self.con, 1)
        try:
            self.p.enviar(self.con, 1)
        except (self.p.SinAprobar, sqlite3.IntegrityError, ValueError):
            pass  # avisar también es válido / raising is fine too
        self.assertEqual(len(filas(self.con, "enviados")), 1)

    def test_alguien_tiene_que_firmar(self):
        for nadie in ("", "   ", None):
            with self.subTest(nadie=nadie), self.assertRaises(ValueError):
                self.p.aprobar(self.con, 1, nadie)

    def test_lo_guardado_sigue_al_volver_a_abrir(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "prueba.db")
            con = abrir(ruta)
            with con:
                con.execute("INSERT INTO borradores (id, mensaje, pedido, texto) VALUES (1, 'M-01', 'P-1', 'Uno')")
            for accion in (lambda c: self.p.editar(c, 1, "Dos"), lambda c: self.p.aprobar(c, 1, "Olga"),
                           lambda c: self.p.enviar(c, 1)):
                try:
                    accion(con)
                finally:
                    con.close()
                con = abrir(ruta)
            enviados = filas(con, "enviados")
            con.close()
        self.assertEqual(enviados, [(1, "Dos", "Olga")])


if __name__ == "__main__":
    unittest.main()
