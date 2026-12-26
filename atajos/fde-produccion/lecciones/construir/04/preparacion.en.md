---
original: 2999338741fe
---
The assistant stores orders and notices in a SQLite database. You program that part in “Run it twice without duplicates.” Here you copy it ready-made: without it, `ver.py 4` and `oficina.py` stop when they run your code.

You need to have used `INSERT`, `SELECT` and `UPDATE` in SQL at some point. If you haven’t, practice them first.

**1. Copy step 3.** From the `proyecto` folder:

```sh
python3 -c "import shutil; shutil.copy('solucion/paso3_guardar.py', 'base')"
python3 probar.py 3
```

On Windows, if `python3` doesn’t exist, use `py` instead. The first line shows nothing and replaces `base/paso3_guardar.py`: if you’ve already filled it in, skip it. The second has to end in `OK`. If it doesn’t, check that you’re in `proyecto` and copy it again.

**2. Look at `with con:`.** Open `base/paso3_guardar.py` and find it in `procesar` (process). A “nobody home” notice writes to two tables. If something fails in between, you can’t be left with just one. `with con:` commits both writes when the block ends, or undoes them if there was an error. In step 4 you’ll also have to commit what you store.

**3. Look at the tables.** In [esquema.py](../../../proyecto/comun/esquema.py), find `borradores` (drafts) and `enviados` (sent). Those are the ones you’ll use now.

If you want more detail, read “The two writes, together” in [that lesson’s reading](../03/lectura.en.md).
