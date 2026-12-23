import unittest

from elegir import paso


def pedido(n, cliente="C-01", fecha="2026-10-05"):
    return {"pedido": n, "cliente": cliente, "fecha": fecha}


def aviso(evento, n, momento, estado="entregado", cliente="C-01"):
    return {"evento": evento, "pedido": n, "cliente": cliente, "momento": momento, "estado": estado}


class Paso2(unittest.TestCase):
    def setUp(self):
        self.p = paso(2)

    def unir(self, pedidos, avisos):
        filas = list(self.p.unir(pedidos, avisos))
        self.assertEqual([f["pedido"] for f in filas], [p["pedido"] for p in pedidos],
                         "una fila por pedido, en el mismo orden / one row per order, same order")
        return {f["pedido"]: f for f in filas}

    def test_las_copias_se_van_y_el_orden_queda(self):
        a, b = {"pedido": "P-2", "bidones": 1}, {"pedido": "P-1", "bidones": 2}
        self.assertEqual(list(self.p.sin_repetir([a, b, dict(a)], "pedido")), [a, b])

    def test_mismo_numero_con_otros_datos_no_es_una_copia(self):
        with self.assertRaises(ValueError):
            self.p.sin_repetir([{"pedido": "P-1", "bidones": 1}, {"pedido": "P-1", "bidones": 9}], "pedido")

    def test_vale_el_momento_y_no_el_orden_de_llegada(self):
        s = self.unir([pedido("P-1")], [aviso("E-2", "P-1", "2026-10-05 15:30"),
                                        aviso("E-1", "P-1", "2026-10-05 09:20", "ausente")])["P-1"]
        self.assertEqual((s["estado"], s["respaldo"], s["momento"], s["evento"]),
                         ("entregado", "confirmado", "2026-10-05 15:30", "E-2"))

    def test_un_solo_pedido_posible_es_inferido(self):
        s = self.unir([pedido("P-1"), pedido("P-2", fecha="2026-10-06"), pedido("P-3", "C-02")],
                      [aviso("E-1", None, "2026-10-05 11:00")])
        self.assertEqual((s["P-1"]["estado"], s["P-1"]["respaldo"], s["P-1"]["evento"]), ("entregado", "inferido", "E-1"))
        for n in ("P-2", "P-3"):
            self.assertEqual((s[n]["estado"], s[n]["respaldo"]), ("sin aviso", "sin resolver"))

    def test_dos_pedidos_posibles_no_se_elige(self):
        s = self.unir([pedido("P-1"), pedido("P-2")], [aviso("E-1", None, "2026-10-05 11:00")])
        for f in s.values():
            self.assertEqual((f["estado"], f["respaldo"], f["momento"], f["evento"]),
                             ("por confirmar", "sin resolver", None, None))

    def test_lo_ya_entregado_no_compite(self):
        s = self.unir([pedido("P-1"), pedido("P-2")], [aviso("E-2", None, "2026-10-05 11:00"),
                                                      aviso("E-1", "P-1", "2026-10-05 10:00")])
        self.assertEqual(s["P-1"]["respaldo"], "confirmado")
        self.assertEqual(s["P-2"]["respaldo"], "inferido")

    def test_a_un_ausente_pudieron_volver(self):
        s = self.unir([pedido("P-1"), pedido("P-2")], [aviso("E-1", "P-1", "2026-10-05 10:00", "ausente"),
                                                      aviso("E-2", None, "2026-10-05 16:00")])
        self.assertEqual({f["respaldo"] for f in s.values()}, {"sin resolver"})


if __name__ == "__main__":
    unittest.main()
