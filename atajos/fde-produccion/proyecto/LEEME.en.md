---
original: 714e6e837660
---
# The project: from complaint to reply

An assistant for the office of a fictional soda and water delivery business. It reads the order spreadsheet and the delivery app’s notices, says what is known about each complaint, prepares a draft and waits for a person to approve it. It runs on your computer, with no accounts, no keys and no network.

This file is the reference. The explanations, the instructions and the worked solutions are in the shortcut’s lessons.

## What you need

Python 3.11 or newer, a terminal and having written short programs with functions, lists and dictionaries. The lesson “Look at the data and write down the number” says what else you’ll use. There’s nothing to install: it uses the standard library, which includes SQLite.

```sh
git clone https://github.com/pathsto/atajos.git
cd atajos/atajos/fde-produccion/proyecto
python3 --version
python3 probar.py --solucion
```

If you don’t use Git, go to the repo page and choose “Code”, then “Download ZIP”. On Windows, if `python3` doesn’t exist, try `py`. The last line has to end in `OK`. If it fails, first check your Python version and that you’re in the `proyecto` folder.

## How to work

You fill in the functions in `base/`. Each one says what it has to return. The first, `fecha_planilla`, is already solved as an example.

| Command | What it does |
|---|---|
| `python3 probar.py 1` | Runs the step 1 tests on your code |
| `python3 ver.py 1 --en` | Shows what your step 1 produces |
| `python3 ver.py 1 --solucion --en` | The same, with the reference solution |
| `python3 caso.py M-40 --version v2 --en` | Opens an eval case: what the model received, what it answered and how it scored |
| `python3 oficina.py --persona Olga --en` | The whole assistant. It needs steps 1, 2, 3, 4 and 6 |
| `python3 oficina.py --reiniciar --en` | Deletes what the assistant saved |
| `python3 segundo/probar.py` | The tests for the second case |
| `python3 conectar/cliente.py --en` | Optional: the messages in an MCP connection. It doesn’t need your steps |
| `python3 conectar/probar.py` | The tests for that connection |

`--en` shows the on-screen text in English. Without it, everything is in Spanish.

The tests look at the result. Your code can be very different from `solucion/` and still be right.

Each step uses the ones before it. If you get stuck, copy the file with the same name from `solucion/` to `base/` and carry on.

It takes several sessions. Nothing is lost between them: your code stays in `base/`, and `python3 probar.py` tells you which steps are complete and which are waiting. If you use Git, work on your own branch and commit at the end of each step. Before you break something on purpose, that commit lets you go back.

Steps and lessons don’t share the same numbers:

| Step | Lesson |
|---|---|
| 1 | [Look at the data and write down the number](../lecciones/entender/04/lectura.en.md) |
| 2 | [Every order with its backing](../lecciones/construir/02/lectura.en.md) |
| 3 | [Run it twice without duplicates](../lecciones/construir/03/lectura.en.md) |
| 4 | [A draft waits for a sign-off](../lecciones/construir/04/lectura.en.md) |
| 5 | [Compare two versions and stop one](../lecciones/construir/06/lectura.en.md) |
| 6 | [Logs, outages and cost](../lecciones/operar/02/lectura.en.md) |

## Names in Spanish

The code and the data use Spanish names, because the business writes in Spanish. Every function’s instructions are in both languages.

| In the code | Meaning |
|---|---|
| `pedido`, `pedidos` | order, orders |
| `aviso`, `evento` | notice sent by the app, its event number |
| `entregado`, `ausente`, `sin aviso` | delivered, nobody home, no notice |
| `respaldo` | backing: where what we know comes from |
| `confirmado`, `inferido`, `sin resolver`, `por confirmar` | confirmed, inferred, unresolved, to confirm |
| `mensaje`, `reclamo` | message, complaint |
| `recibido`, `respondido` | received, answered |
| `momento` | when it happened |
| `borrador`, `aprobar`, `editar`, `enviar` | draft, approve, edit, send |
| `acierto`, `falla`, `grave` | right, failure, serious failure |
| `espera`, `unir`, `procesar`, `sale` | wait, join, process, “it goes out” |
| `registro`, `costo` | log, cost |
| `probar.py`, `ver.py`, `caso.py`, `oficina.py` | test, show, case, office |

## Where everything is

| Place | Contents |
|---|---|
| `datos/` | One week of orders, notices and messages |
| `generar_datos.py` | The script that builds them, with a fixed seed |
| `base/` | Six files to fill in, one per step |
| `solucion/` | One possible solution for each |
| `comun/` | What’s already done: reading, tables, fake model and scoring rules |
| `casos/` | The eval cases, the written answers and their labels |
| `pruebas/` | The tests for each step |
| `segundo/` | Another case, with other data, to solve without a guide |
| `conectar/` | An MCP server for learning and its client, for [Connecting the assistant with MCP](../lecciones/construir/07/lectura.en.md) |
| `salidas/` | What `ver.py` and `conectar/cliente.py` print, in case you can’t run them. The English ones end in `.en.txt` |
| `mi-salida/` | The database and log that `oficina.py` leaves. Git ignores it |
| `mi_prueba.py` | You create it in step 5. Git ignores it |

## What’s made up

- **The people, phone numbers, orders and messages.** Phone numbers start with 000 and names are “Persona Inventada” (made-up person) and a number.
- **The model.** It’s a fake model: it looks up an answer in `casos/respuestas.json` that was written by whoever built the project, with mistakes on purpose. Whatever the eval shows says nothing about a real model.
- **The tokens and prices.** They’re there to practice the calculation.
- **The sending.** “Sending” adds a row to a table. Nobody receives anything.

## Optional: where a real model would go

The project is complete without this step. If you ever take it, there’s only one place to change: `oficina.py` creates the model with `FakeModel("v1", ...)`. You’d replace it with a class of your own that has the same method.

```python
class RealModel:
    version = "model name and date"

    def responder(self, prompt, clave, timeout=None):
        # Call the provider with prompt and that timeout.
        # If it doesn't answer in time, raise TimeoutError. If you can't connect, ConnectionError.
        return {"texto": ..., "tokens_entrada": ..., "tokens_salida": ...}
```

Before you connect it, settle five things.

1. **Permission.** The customer’s text leaves your computer for another company. With this fictional data that’s fine. With a business’s data, whoever answers for it has to agree in writing.
2. **The key.** It goes in an environment variable or a secrets manager, never in the code or in Git.
3. **The eval, again.** The answers will be different and may change from one run to the next. Run the 16 cases again and read them.
4. **The scoring rules.** `comun/juzgar.py` recognizes this project’s phrases. It will get new text wrong more often. Score by hand and compare with the rules before you trust them.
5. **A spending cap**, set at the provider and not only in your code.

Human approval stays as it is.

The text and code of this project are distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en).
