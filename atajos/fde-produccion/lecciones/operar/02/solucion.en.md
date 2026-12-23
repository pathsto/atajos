---
original: 694085b886a7
---
# The code

```python
CAMPOS = ("momento", "mensaje", "pedido", "version", "resultado", "tokens_entrada", "tokens_salida")

def linea_de_registro(datos):
    return {c: datos[c] for c in CAMPOS if c in datos}

def pedir_borrador(modelo, prompt, clave, timeout=10):
    try:
        r = modelo.responder(prompt, clave, timeout=timeout)
    except (TimeoutError, ConnectionError):
        return {"texto": None, "resultado": "sin respuesta", "tokens_entrada": 0, "tokens_salida": 0}
    hay = bool(r["texto"] and r["texto"].strip())
    return {**r, "texto": r["texto"] if hay else None, "resultado": "ok" if hay else "sin respuesta"}
```

An empty text counts as “no answer” and keeps its tokens, because that call did report how much it used. `costo` is in [paso6_operar.py](../../../proyecto/solucion/paso6_operar.py).

**The list of fields.** `mensaje` and `pedido` lead to the case. `momento` says when it failed. `version` and `resultado` let you count. The tokens give the cost. If you wrote down another field, it has to answer a question those seven don’t. The phone number or the name don’t pass that test: the message number already leads there.

**Counting complaints.** If you followed the steps and quit at the next complaint, there are 4 `sin respuesta` lines from 3 complaints: M-16, M-17 twice and M-18. Every one that was shown counts, even if you skipped it.

# Break it on purpose

With the two expected failures, the program stops and says `KeyError: 'M-17'`. With `Exception`, it finishes and shows this:

```text
NORMAL WEEK
  ok              14
  no answer        2
```

It looks as if the model was slow twice. One was our own mistake, and this way nobody will look for it. I’d rather see it. In a program that serves people all day you can do something in between: move on to the next complaint and log that case with a different result, such as “program error”, that reaches Elsa. What you don’t want is for both things to have the same name.

# No steps

**A.** One possible runbook:

1. **Recognize it.** Two complaints in a row say “none, the model didn’t answer”.
2. **Keep serving customers.** The status and time on the screen are good. Write the reply with option `e` and approve it.
3. **Careful.** If the backing isn’t “confirmed”, don’t state the delivery. Ask.
4. **Test.** Open any website on the same computer. If it doesn’t load, the problem is the internet: call the connection provider.
5. **If the internet works,** quit with `q`, wait ten minutes and open the assistant again.
6. **Check.** Two complaints in a row show a draft, and what they say matches the status.
7. **If nothing changes,** tell Elsa, with the time and the message numbers. Don’t send her the customer’s text or phone number.

Yours can have different times. It has to say how to serve customers meanwhile, how to check that it’s fixed and whom to call. The fake model doesn’t use the internet, so step 4 is for the day there’s a real one.

**B, optional.** That’s 200 + 40 = 240 calls. 240 × 1.70 = **408 pesos** a month. Each complaint costs 408 ÷ 200 = **2.04 pesos**. At 1.70 per complaint you’d have forgotten the second attempts.

**C, optional.** The message number already leads to the case, in a system with its own access. Copying the name creates another place to protect and delete. If searching is slow, it’s better to improve the search by number or time. If it were truly needed, whoever answers for the data decides, along with who sees it and how long it’s kept.
