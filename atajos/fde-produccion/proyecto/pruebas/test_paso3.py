import os
import sqlite3
import tempfile
import unittest

from comun.esquema import abrir, filas
from elegir import paso

PEDIDO = {"pedido": "P-1", "cliente": "C-01", "nombre": "Persona Inventada 01", "telefono": "000-555-0101",
          "fecha": "2026-10-05", "zona": None, "bidones": None}
AUSENTE = {"evento": "E-1", "pedido": "P-1", "cliente": "C-01", "momento": "2026-10-05 09:20", "estado": "ausente"}
ENTREGADO = {**AUSENTE, "evento": "E-2", "momento": "2026-10-05 15:30", "estado": "entregado"}


class Paso3(unittest.TestCase):
    def setUp(self):
        self.p = paso(3)
        self.carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(self.carpeta.cleanup)
        self.ruta = os.path.join(self.carpeta.name, "prueba.db")
        self.abiertas = []
        self.addCleanup(lambda: [c.close() for c in self.abiertas])

    def abrir(self):
        """Cierra lo anterior sin confirmar, como si se hubiera cortado el programa."""
        for c in self.abiertas:
            c.close()
        self.abiertas = [abrir(self.ruta)]
        return self.abiertas[0]

    def test_guardar_dos_veces_y_corregir(self):
        self.p.guardar_pedidos(self.abrir(), [PEDIDO])
        self.p.guardar_pedidos(self.abrir(), [{**PEDIDO, "bidones": 3}])
        guardados = filas(self.abrir(), "pedidos")
        self.assertEqual(len(guardados), 1)
        self.assertEqual(guardados[0][-1], 3, "tiene que quedar el dato nuevo / the new value must stay")

    def test_el_aviso_repetido_no_cambia_nada(self):
        self.assertTrue(self.p.procesar(self.abrir(), AUSENTE))
        self.assertFalse(self.p.procesar(self.abrir(), AUSENTE))
        con = self.abrir()
        self.assertEqual(len(filas(con, "eventos")), 1)
        self.assertEqual(filas(con, "visitas_a_pagar"), [("P-1", "2026-10-05 09:20")])

    def test_solo_el_ausente_suma_una_visita(self):
        self.p.procesar(self.abrir(), ENTREGADO)
        self.p.procesar(self.abrir(), AUSENTE)
        con = self.abrir()
        self.assertEqual(len(filas(con, "eventos")), 2)
        self.assertEqual(filas(con, "visitas_a_pagar"), [("P-1", "2026-10-05 09:20")])

    def test_un_corte_en_el_medio_no_pierde_la_visita(self):
        con = self.abrir()
        con.execute("CREATE TRIGGER corte BEFORE INSERT ON visitas_a_pagar BEGIN SELECT RAISE(ABORT, 'corte'); END")
        con.commit()
        with self.assertRaises(sqlite3.Error):
            self.p.procesar(con, AUSENTE)
        con = self.abrir()
        con.execute("DROP TRIGGER corte")
        con.commit()
        self.p.procesar(self.abrir(), AUSENTE)
        con = self.abrir()
        self.assertEqual(len(filas(con, "eventos")), 1)
        self.assertEqual(len(filas(con, "visitas_a_pagar")), 1,
                         "la visita se perdió o se duplicó / the visit was lost or duplicated")


if __name__ == "__main__":
    unittest.main()
