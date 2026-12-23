"""Tu solución del segundo caso va acá. / Your solution to the second case goes here.

resolver(carpeta, hoy) lee prestamos.csv, buzon.jsonl y recordatorios.csv de esa carpeta y devuelve:

{
  "prestamos": {
    "T-201": {
      "estado":   "devuelto", "pendiente" o "sin resolver",
      "respaldo": "confirmado" o "inferido" si está devuelto; None si no,
      "devuelto": "2026-11-08 17:32" en hora local, o None,
      "tarde":    True o False si está devuelto; None si no,
    }, ...
  },
  "a_recordar": [préstamos pendientes que ya vencieron, en el orden de la planilla],
  "a_revisar":  [préstamos sin resolver, en el orden de la planilla],
  "recordatorios_equivocados": [números de recordatorio, como "R-301", en el orden del archivo:
                                los enviados después de una devolución confirmada],
}

hoy es una fecha, como "2026-11-16". Vence al terminar el día que dice la planilla.

EN: resolver(carpeta, hoy) reads the three files in that folder (carpeta) and returns the structure
above. estado (status) is "devuelto" (returned), "pendiente" (outstanding) or "sin resolver"
(unresolved). respaldo (backing) is "confirmado" or "inferido" if returned, None otherwise. devuelto
is the local time or None. tarde (late) is True or False if returned, None otherwise. a_recordar:
outstanding loans already overdue. a_revisar: unresolved loans. Both in spreadsheet order.
recordatorios_equivocados: reminder numbers, such as "R-301", in file order: those sent after a
confirmed return. hoy (today) is a date. A loan is due at the end of the day in the spreadsheet.
"""


def resolver(carpeta, hoy):
    raise NotImplementedError("Falta tu solución / Your solution goes here: segundo/resolver.py")
