---
original: 52533350c76e
---
# The code

```python
def procesar(con, aviso):
    with con:
        nuevo = con.execute(
            "INSERT INTO eventos (evento, pedido, cliente, momento, estado)"
            " VALUES (:evento, :pedido, :cliente, :momento, :estado)"
            " ON CONFLICT (evento) DO NOTHING", aviso).rowcount == 1
        if nuevo and aviso["estado"] == "ausente":
            con.execute("INSERT INTO visitas_a_pagar (pedido, momento) VALUES (:pedido, :momento)", aviso)
    return nuevo
```

`guardar_pedidos` uses `ON CONFLICT (pedido) DO UPDATE` to keep the new data. It’s in [paso3_guardar.py](../../../proyecto/solucion/paso3_guardar.py). Looking up the event with a `SELECT` and committing everything together at the end is also correct for a program that runs on its own. If two copies ran at once, the primary key would prevent the duplicate and one of them would get an error.

The real output:

```text
RUN 1: 55 new notices, 4 repeated
  pedidos           60
  eventos           55
  visitas_a_pagar    7
  situacion         60
RUN 2: 0 new notices, 59 repeated
  pedidos           60
  eventos           55
  visitas_a_pagar    7
  situacion         60
  Is everything the same? yes
COMPLAINTS: 16
  confirmed         10
  inferred           1
  unresolved         5
```

# Break it on purpose

The first run leaves **8** visits: the 7 plus an extra one, from the repeated E-501 notice. The second leaves **16**, because it adds all 8 again. `ver.py` answers “Is everything the same? NO”. If you’d run it only once, 8 instead of 7 would have passed as correct.

# With the result in front of you

**A.** It isn’t extra. The seventh is P-341’s: at 09:20 nobody was home and at 15:30 it was delivered. Its current status is “delivered”, but the failed visit happened and gets paid. The status and the list of events answer different questions.

**B.** One possible answer: “That week, people who complained and got a reply waited a median of 85 minutes. In 10 of the 16 complaints, the driver had already recorded what happened with that order. The answer was in a system the office checks by hand.”

That already points to a first version: showing that information next to the complaint. The other 6 will still need a question or a phone call.

# Decide

**C.** If it sends first and gets interrupted, it isn’t recorded as sent when it runs again: **it goes out twice**. If it records first and gets interrupted, it’s recorded as sent and **never goes out**. The database and WhatsApp don’t share a transaction, so one of the two risks stays.

For a reminder I’d send first. Getting it twice is annoying, and not getting it can cost someone their appointment. I’d record first when repeating does more harm than missing, and I’d add a check on the ones left halfway. If the messaging service accepts an identifier of yours to discard repeats, using it reduces the problem.
