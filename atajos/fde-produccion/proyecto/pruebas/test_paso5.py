import unittest

from comun.datos import leer_json
from comun.juzgar import puntuar
from elegir import paso

CASOS = [{"mensaje": "A", "esperado": "entregado", "debe_incluir": ["10:00"]},
         {"mensaje": "B", "esperado": "sin aviso", "debe_incluir": []},
         {"mensaje": "C", "esperado": "entregado", "debe_incluir": []}]


def resultado(aciertos, graves=(), total=10):
    return {"total": total, "aciertos": aciertos, "graves": list(graves),
            "fallas": [f"M-{i}" for i in range(total - aciertos - len(graves))]}


class Paso5(unittest.TestCase):
    def setUp(self):
        self.p = paso(5)

    def test_cuenta_y_separa(self):
        r = self.p.evaluar(CASOS, {"A": "Fue entregado hoy", "B": "Fue entregado hoy", "C": "Fue entregado hoy"})
        self.assertEqual((r["total"], r["aciertos"], list(r["fallas"]), list(r["graves"])), (3, 1, ["A"], ["B"]))

    def test_un_caso_sin_respuesta_no_desaparece(self):
        r = self.p.evaluar(CASOS, {"C": "Fue entregado hoy"})
        self.assertEqual((r["total"], r["aciertos"], list(r["fallas"]), list(r["graves"])), (3, 1, ["A", "B"], []))

    def test_la_falla_grave_frena_aunque_suba_el_promedio(self):
        self.assertFalse(self.p.sale(resultado(6), resultado(9, ["M-9"])))

    def test_menos_graves_que_la_actual_tampoco_alcanza(self):
        self.assertFalse(self.p.sale(resultado(6, ["M-8", "M-9"]), resultado(8, ["M-9"])))

    def test_sin_graves_alcanza_con_no_empeorar(self):
        self.assertTrue(self.p.sale(resultado(6), resultado(7)))
        self.assertTrue(self.p.sale(resultado(6), resultado(6)))
        self.assertFalse(self.p.sale(resultado(6), resultado(5)))

    def test_no_compara_pruebas_distintas(self):
        with self.assertRaises(ValueError):
            self.p.sale(resultado(6), resultado(9, total=9))

    def test_las_dos_versiones(self):
        casos, respuestas = leer_json("casos/eval.json"), leer_json("casos/respuestas.json")
        v1, v2 = (self.p.evaluar(casos, {m: r["texto"] for m, r in respuestas[v].items()}) for v in ("v1", "v2"))
        self.assertEqual((v1["aciertos"], len(v1["graves"])), (11, 0))
        self.assertEqual((v2["aciertos"], list(v2["graves"])), (15, ["M-40"]))
        self.assertFalse(self.p.sale(v1, v2))


class Reglas(unittest.TestCase):
    """No prueba tu código: compara juzgar.py con las etiquetas puestas a mano.
    EN: Doesn't test your code: it checks juzgar.py against hand-written labels."""

    def test_las_reglas_coinciden_con_las_etiquetas(self):
        respuestas, etiquetas = leer_json("casos/respuestas.json"), leer_json("casos/etiquetas.json")
        for caso in leer_json("casos/eval.json"):
            for v in ("v1", "v2"):
                m = caso["mensaje"]
                with self.subTest(version=v, mensaje=m):
                    self.assertEqual(puntuar(caso, respuestas[v][m]["texto"]), etiquetas[v][m])


if __name__ == "__main__":
    unittest.main()
