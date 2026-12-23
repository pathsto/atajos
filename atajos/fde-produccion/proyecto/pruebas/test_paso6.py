import json
import unittest

from comun.fake_modelo import FakeModel
from elegir import paso

TODO = {"momento": "2026-10-06 14:31", "mensaje": "M-17", "pedido": "P-320", "version": "v1", "resultado": "ok",
        "tokens_entrada": 300, "tokens_salida": 20, "nombre": "Persona Inventada 03", "telefono": "000-555-0103",
        "texto": "Llamame al 000-555-0199", "error": "falló al escribirle a 000-555-0103",
        "direccion": "Calle Inventada 123"}


class Contesta:
    def __init__(self, texto):
        self.texto = texto

    def responder(self, prompt, clave, timeout=None):
        return {"texto": self.texto, "tokens_entrada": 100, "tokens_salida": 5}


class Falla:
    def __init__(self, error):
        self.error = error

    def responder(self, prompt, clave, timeout=None):
        raise self.error


class Paso6(unittest.TestCase):
    def setUp(self):
        self.p = paso(6)

    def test_el_registro_no_lleva_datos_personales(self):
        linea = json.dumps(self.p.linea_de_registro(TODO), ensure_ascii=False)
        for dato in ("Persona Inventada", "000-555", "Llamame", "Calle Inventada"):
            self.assertNotIn(dato, linea)

    def test_el_registro_sirve_para_encontrar_el_caso(self):
        linea = self.p.linea_de_registro(TODO)
        for campo in ("momento", "mensaje", "pedido", "version", "resultado", "tokens_entrada", "tokens_salida"):
            self.assertEqual(linea[campo], TODO[campo])

    def test_un_campo_que_nadie_previo_no_pasa(self):
        linea = self.p.linea_de_registro({**TODO, "campo_futuro": "x"})
        self.assertLessEqual(set(linea), {"momento", "mensaje", "pedido", "version", "resultado", "tokens_entrada", "tokens_salida"})

    def test_cuando_contesta(self):
        r = self.p.pedir_borrador(Contesta("Hola"), {}, "M-17")
        self.assertEqual((r["texto"], r["resultado"], r["tokens_entrada"], r["tokens_salida"]), ("Hola", "ok", 100, 5))

    def test_cuando_no_contesta(self):
        for modelo in (FakeModel(caido=True), Falla(TimeoutError()), Falla(ConnectionError())):
            r = self.p.pedir_borrador(modelo, {}, "M-17")
            self.assertEqual((r["texto"], r["resultado"], r["tokens_entrada"], r["tokens_salida"]), (None, "sin respuesta", 0, 0))

    def test_respeta_el_timeout(self):
        self.assertIsNone(self.p.pedir_borrador(FakeModel(), {}, "M-37", timeout=10)["texto"])
        self.assertTrue(self.p.pedir_borrador(FakeModel(), {}, "M-37", timeout=20)["texto"])

    def test_un_texto_vacio_no_es_un_borrador_pero_se_cobra(self):
        r = self.p.pedir_borrador(Contesta("  "), {}, "M-17")
        self.assertEqual((r["texto"], r["resultado"], r["tokens_entrada"]), (None, "sin respuesta", 100))

    def test_un_error_del_programa_se_ve(self):
        with self.assertRaises(KeyError):
            self.p.pedir_borrador(Falla(KeyError("M-99")), {}, "M-99")

    def test_costo(self):
        lineas = [{"tokens_entrada": 1000, "tokens_salida": 100}, {"tokens_entrada": 0, "tokens_salida": 0}]
        self.assertAlmostEqual(self.p.costo(lineas, 4000, 20000), 6.0)
        self.assertEqual(self.p.costo([], 4000, 20000), 0)


if __name__ == "__main__":
    unittest.main()
