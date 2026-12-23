"""Pruebas del segundo caso. / Tests for the second case.

    python3 segundo/probar.py                 tu resolver.py / your resolver.py
    python3 segundo/probar.py --solucion      la solución de referencia / the reference solution
    python3 segundo/probar.py --huecos        comprueba que resolver.py esté sin completar (para el CI)
"""

import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from segundo.generar import HOY, escribir, generar  # noqa: E402

ARCHIVOS = ("prestamos.csv", "buzon.jsonl", "recordatorios.csv")

if "--solucion" in sys.argv:
    from segundo.solucion import resolver  # noqa: E402
else:
    from segundo.resolver import resolver  # noqa: E402


def prestamo(n, herramienta="taladro", salida="02/11/2026", vence="09/11/2026"):
    return {"prestamo": n, "socio": "S-01", "herramienta": herramienta, "salida": salida, "vence": vence}


def lectura(l, n, momento, revision=1, herramienta="taladro"):
    return {"lectura": l, "revision": revision, "prestamo": n, "herramienta": herramienta, "momento": momento}


def recordatorio(r, n, enviado):
    return {"recordatorio": r, "prestamo": n, "enviado": enviado}


class Casos(unittest.TestCase):
    maxDiff = None

    def correr(self, prestamos, lecturas, recordatorios=(), hoy="2026-11-16"):
        with tempfile.TemporaryDirectory() as carpeta:
            escribir(carpeta, prestamos, lecturas, list(recordatorios) or [recordatorio("R-0", prestamos[0]["prestamo"], "2026-11-01 10:00")])
            return resolver(carpeta, hoy)

    def test_de_noche_no_es_tarde(self):
        # 01:30 UTC del 10 son las 22:30 del 9, el día que vence.
        p = self.correr([prestamo("T-1")], [lectura("L-1", "T-1", "2026-11-10T01:30Z")])["prestamos"]["T-1"]
        self.assertEqual((p["devuelto"], p["tarde"]), ("2026-11-09 22:30", False))

    def test_al_dia_siguiente_es_tarde(self):
        p = self.correr([prestamo("T-1")], [lectura("L-1", "T-1", "2026-11-10T03:00Z")])["prestamos"]["T-1"]
        self.assertEqual((p["devuelto"], p["tarde"]), ("2026-11-10 00:00", True))

    def test_la_correccion_gana_llegue_cuando_llegue(self):
        mala, buena = lectura("L-1", "T-1", "2026-11-05T15:00Z"), lectura("L-1", "T-2", "2026-11-05T15:00Z", 2)
        for orden in ([mala, buena], [buena, mala], [mala, buena, mala]):
            r = self.correr([prestamo("T-1"), prestamo("T-2")], orden)["prestamos"]
            self.assertEqual((r["T-1"]["estado"], r["T-2"]["estado"]), ("pendiente", "devuelto"))

    def test_sin_numero_y_un_solo_prestamo_posible(self):
        r = self.correr([prestamo("T-1"), prestamo("T-2", "escalera"), prestamo("T-3", salida="06/11/2026", vence="13/11/2026")],
                        [lectura("L-1", "", "2026-11-05T15:00Z")])["prestamos"]
        self.assertEqual((r["T-1"]["estado"], r["T-1"]["respaldo"], r["T-1"]["tarde"]), ("devuelto", "inferido", False))
        self.assertEqual(r["T-2"]["estado"], "pendiente")
        self.assertEqual(r["T-3"]["estado"], "pendiente", "T-3 salió después de la lectura / T-3 left after the reading")

    def test_con_dos_posibles_no_se_elige_ni_se_reclama(self):
        r = self.correr([prestamo("T-1"), prestamo("T-2")], [lectura("L-1", "", "2026-11-05T15:00Z")])
        self.assertEqual({p["estado"] for p in r["prestamos"].values()}, {"sin resolver"})
        self.assertEqual((list(r["a_recordar"]), list(r["a_revisar"])), ([], ["T-1", "T-2"]))

    def test_lo_ya_confirmado_no_compite(self):
        for orden in (1, -1):
            r = self.correr([prestamo("T-1"), prestamo("T-2")], [lectura("L-1", "", "2026-11-05T15:00Z"),
                                                                lectura("L-2", "T-1", "2026-11-05T16:00Z")][::orden])
            self.assertEqual([p["respaldo"] for p in r["prestamos"].values()], ["confirmado", "inferido"])

    def test_lo_inferido_no_alcanza_para_acusar_un_error(self):
        r = self.correr([prestamo("T-1")], [lectura("L-1", "", "2026-11-05T15:00Z")], [recordatorio("R-1", "T-1", "2026-11-10 10:30")])
        self.assertEqual(list(r["recordatorios_equivocados"]), [])

    def test_se_recuerda_recien_despues_de_vencer(self):
        self.assertEqual(list(self.correr([prestamo("T-1")], [lectura("L-1", "T-1", "2026-11-05T15:00Z", 1),
                                                             lectura("L-1", "", "2026-11-05T15:00Z", 2, "escalera")],
                                          hoy="2026-11-09")["a_recordar"]), [])
        self.assertEqual(list(self.correr([prestamo("T-1"), prestamo("T-2", "escalera")],
                                          [lectura("L-1", "T-2", "2026-11-05T15:00Z", herramienta="escalera")],
                                          hoy="2026-11-10")["a_recordar"]), ["T-1"])

    def test_recordatorio_equivocado(self):
        r = self.correr([prestamo("T-1"), prestamo("T-2")], [lectura("L-1", "T-1", "2026-11-10T14:00Z"),
                                                            lectura("L-2", "T-2", "2026-11-10T14:00Z")],
                        [recordatorio("R-1", "T-1", "2026-11-10 10:30"), recordatorio("R-2", "T-2", "2026-11-10 11:30")])
        self.assertEqual(list(r["recordatorios_equivocados"]), ["R-2"])

    def test_datos_completos(self):
        for semilla in (77, 78, 81, 90, 123):
            filas, lecturas, recordatorios, verdad = generar(semilla)
            with self.subTest(semilla=semilla), tempfile.TemporaryDirectory() as carpeta:
                escribir(carpeta, filas, lecturas, recordatorios)
                r = resolver(carpeta, HOY)
                self.assertEqual({n: dict(p) for n, p in r["prestamos"].items()}, verdad["prestamos"])
                for clave in ("a_recordar", "a_revisar", "recordatorios_equivocados"):
                    self.assertEqual(list(r[clave]), verdad[clave], clave)

    def test_dos_veces_da_lo_mismo_y_no_toca_los_datos(self):
        datos = AQUI / "datos"
        antes = {a: (datos / a).read_bytes() for a in ARCHIVOS}
        self.assertEqual(resolver(datos, HOY), resolver(datos, HOY))
        self.assertEqual({a: (datos / a).read_bytes() for a in ARCHIVOS}, antes)


class Datos(unittest.TestCase):
    def test_la_semilla_da_los_mismos_archivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            escribir(carpeta, *generar()[:3])
            for a in ARCHIVOS:
                self.assertEqual((Path(carpeta) / a).read_bytes(), (AQUI / "datos" / a).read_bytes(), a)


if __name__ == "__main__":
    if "--huecos" in sys.argv:
        try:
            resolver(AQUI / "datos", HOY)
        except NotImplementedError:
            print("segundo caso: espera tu código / waiting for your code")
            sys.exit(0)
        sys.exit("segundo/resolver.py ya está completo / is already filled in")
    unittest.main(argv=sys.argv[:1])
