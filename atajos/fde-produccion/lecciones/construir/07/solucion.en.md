---
original: 9ac2b7daf98c
---
# Part one

1. In the answer to request 2, `tools/list`. It contains `inputSchema`, with the pattern `^P-[0-9]{3}$`.
2. Request 4 gets an `error`: “Unknown tool”. The protocol couldn’t make the call because that tool doesn’t exist. Request 5 gets a `result` with `isError: true`: the tool exists, ran and rejected the data. That text goes back to the model, which can correct itself and ask properly.
3. Number **6**. It brought back the status of P-301, which belongs to someone else. It’s a read, with a valid number, and the other limits let it through.

# Part two

One solution:

```python
def buscar(con, pedido, cliente):
    fila = con.execute(
        "SELECT s.pedido, s.estado, s.respaldo, s.momento FROM pedidos p JOIN situacion s USING (pedido)"
        " WHERE s.pedido = ? AND p.cliente = ?", (pedido, cliente)).fetchone()
    return dict(fila) if fila else None
```

Looking up the order’s customer first and comparing in Python also works, if you return `None` when it doesn’t match.

With the correction, request 6 gets “There is no order with that number for this customer.” Request 3 stays the same, and you have to check it: a limit that also rejects what’s valid is no use.

If you added the check in `servidor.py` instead of `consulta.py`, `cliente.py` will show the right thing and the tests will keep failing, because they test `buscar`.

# Part three

7. The hole comes back. A model that obeyed can send the customer who owns P-301. The fact that decides the permission can’t come from the same place as someone else’s text.
8. You’d gain a clearer explanation for someone who got the number wrong. You’d lose something too: anyone could find out which numbers exist, by trying them one at a time. At the delivery business it’s enough for the office to see the reason in its own log.
9. No. One program and one query: a function is enough. That would change if another application needed the same thing.

# Part four

Sentences 1, 3 and 5 are wrong.

- **1.** Reading someone else’s order is reading too. What stops it is comparing it with the customer being served.
- **3.** `readOnlyHint` is a note. What prevents writing is that there’s no tool for it and that the database rejects it.
- **5.** MCP carries the requests and doesn’t check where the idea came from. The message can still influence the model. What’s limited is what it can get.

# Check it on your own

- All six tests give `OK` with your code, and you saw two fail beforehand.
- You can point to the exact message in the output where each obedient request is stopped.
- Your `buscar` doesn’t get the customer’s identity from the model.
- You can say what this server lacks for real work.

The order names and the answers come from a run of this code. They don’t show how a model behaves.
