---
original: b16bb2b41ce3
---
# The code

```python
def editar(con, borrador, texto):
    with con:
        con.execute("UPDATE borradores SET texto = ?, aprobado_por = NULL WHERE id = ?", (texto, borrador))

def enviar(con, borrador):
    with con:
        copiado = con.execute(
            "INSERT INTO enviados (borrador, texto, aprobado_por)"
            " SELECT id, texto, aprobado_por FROM borradores WHERE id = ? AND aprobado_por IS NOT NULL"
            " ON CONFLICT (borrador) DO NOTHING", (borrador,)).rowcount
        if copiado == 0 and not con.execute("SELECT 1 FROM enviados WHERE borrador = ?", (borrador,)).fetchone():
            raise SinAprobar(borrador)
```

`with con:` commits each change. Without it, the program says “Sent” and the message is gone the next time you open it.

The condition `aprobado_por IS NOT NULL` is in the same statement that copies the text. Reading the draft first, checking the sign-off and then inserting also passes the tests. The complete file is [paso4_aprobar.py](../../../proyecto/solucion/paso4_aprobar.py).

**The two incomplete ones.** M-08 asks what time the jugs were left and the draft answers “recorded as delivered today”, without the time. “At 11:30” is missing. M-09 says they’re checking and doesn’t say when they’ll write again. One possible text: “We don’t have a notice from the driver yet. We’ll call them and write to you before 18:30.” If you promise a time, someone has to keep it.

# Break it on purpose

The first attempt after the edit goes out. `enviados` now holds the text with the added sentence, “Mañana pasamos a la tarde” (we’ll come tomorrow afternoon), signed off by Olga, who never read it. By the time Olga approves the new text it’s too late: it’s already recorded as sent.

# Decide

**A.** No. The notice carries no order number, and stating the delivery turns a deduction into a fact. “We have a delivery in your name today at 11:20, with no order number. Did you get it?” says exactly what the systems know and gets the missing piece.

**B.** The sign-off was valid for that text, and the text stopped being true. The approval also depended on the situation Olga had in front of her.

One possible check: store the event or status that was shown along with the approval, compare it with the current one right before sending and, if it changed, ask for a new approval. Having approvals expire after a few minutes works too. It’s simpler and lets through any change that happens within that window.

Our project doesn’t solve this. In `oficina.py`, approving and sending happen together, and the import only runs when you open it. If Olga leaves the screen open for an hour, she approves with old data. It goes on the list of what’s missing.
