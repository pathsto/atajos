El asistente guarda pedidos y avisos en una base SQLite. Esa parte se programa en «Correr dos veces sin duplicar». Acá la copiás hecha: sin ella, `ver.py 4` y `oficina.py` se detienen con tu código.

Tenés que haber usado alguna vez `INSERT`, `SELECT` y `UPDATE` en SQL. Si no, practicalos antes.

**1. Copiá el paso 3.** Desde la carpeta `proyecto`:

```sh
python3 -c "import shutil; shutil.copy('solucion/paso3_guardar.py', 'base')"
python3 probar.py 3
```

En Windows, si `python3` no existe, poné `py` en su lugar. La primera línea no muestra nada y reemplaza `base/paso3_guardar.py`: si ya lo completaste, salteala. La segunda tiene que terminar en `OK`. Si no, revisá que estés en `proyecto` y volvé a copiarlo.

**2. Mirá `with con:`.** Abrí `base/paso3_guardar.py` y buscalo en `procesar`. Un aviso «ausente» escribe en dos tablas. Si algo falla en el medio, no puede quedar una sola. `with con:` confirma las dos escrituras al terminar el bloque, o las deshace si hubo un error. En el paso 4 también vas a tener que confirmar lo que guardás.

**3. Mirá las tablas.** En [esquema.py](../../../proyecto/comun/esquema.py), buscá `borradores` y `enviados`. Son las que vas a usar ahora.

Si querés más detalle, leé «Las dos escrituras, juntas» en [la lectura de esa lección](../03/lectura.md).
