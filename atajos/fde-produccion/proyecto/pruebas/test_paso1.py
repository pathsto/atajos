import unittest

from comun.datos import leer_jsonl
from elegir import paso


def mensaje(tipo, recibido, respondido):
    return {"tipo": tipo, "recibido": recibido, "respondido": respondido}


class Paso1(unittest.TestCase):
    def setUp(self):
        self.p = paso(1)

    def test_cada_sistema_con_su_orden(self):
        self.assertEqual(self.p.fecha_planilla("05/10/2026"), "2026-10-05")
        self.assertEqual(self.p.fecha_app("10/05/2026"), "2026-10-05")
        self.assertEqual(self.p.fecha_planilla("31/12/2026"), "2026-12-31")
        self.assertEqual(self.p.fecha_app("12/31/2026"), "2026-12-31")

    def test_una_fecha_imposible_no_se_adivina(self):
        for funcion, texto in ((self.p.fecha_planilla, "12/31/2026"), (self.p.fecha_app, "31/12/2026"),
                               (self.p.fecha_planilla, "30/02/2026"), (self.p.fecha_app, "")):
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                funcion(texto)

    def test_mediana_y_sin_respuesta(self):
        lote = [mensaje("reclamo", "2026-10-05 10:00", "2026-10-05 10:30"),
                mensaje("reclamo", "2026-10-05 10:00", "2026-10-05 12:00"),
                mensaje("reclamo", "2026-10-05 23:50", "2026-10-06 00:30"),
                mensaje("reclamo", "2026-10-05 11:00", None),
                mensaje("consulta", "2026-10-05 10:00", "2026-10-05 10:01")]
        mediana, sin_respuesta = self.p.espera(lote, "reclamo")
        self.assertAlmostEqual(mediana, 40)
        self.assertEqual(sin_respuesta, 1)

    def test_nadie_tuvo_respuesta(self):
        self.assertEqual(tuple(self.p.espera([mensaje("reclamo", "2026-10-05 10:00", None)], "reclamo")), (None, 1))

    def test_la_semana(self):
        mediana, sin_respuesta = self.p.espera(leer_jsonl("mensajes.jsonl"), "reclamo")
        self.assertAlmostEqual(mediana, 85)
        self.assertEqual(sin_respuesta, 1)


if __name__ == "__main__":
    unittest.main()
