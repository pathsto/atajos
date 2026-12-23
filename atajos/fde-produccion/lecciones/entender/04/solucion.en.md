---
original: 9c03e9696bda
---
# The code

```python
def espera(mensajes, tipo):
    formato = "%Y-%m-%d %H:%M"
    del_tipo = [m for m in mensajes if m["tipo"] == tipo]
    minutos = [(datetime.strptime(m["respondido"], formato) - datetime.strptime(m["recibido"], formato))
               / timedelta(minutes=1) for m in del_tipo if m["respondido"]]
    return (median(minutos) if minutos else None), len(del_tipo) - len(minutos)
```

`fecha_app` is the same as `fecha_planilla` with `"%m/%d/%Y"`. The whole file is [paso1_mirar.py](../../../proyecto/solucion/paso1_mirar.py). `strptime` already raises `ValueError` for an impossible date, and `median` fails on an empty list, which is why the `if` is there.

Splitting the text on `/` and building a `date` works too, as long as February 30 still raises an error. Adjusting an invalid date so the program can carry on is making data up.

# Break it on purpose

With `fecha_app` the wrong way round, `ver.py 1` runs without errors and shows `10/05/2026 -> 2026-05-10`. The program works. What warns you are the tests and your own eyes: an October delivery ended up in May. Later on the damage would be different, and silent too: notices without an order number are matched by day and wouldn’t find any order.

Keep the habit. After you convert a value, look at one converted value and ask yourself whether it makes sense.

# Decide

**A.** Every date in the spreadsheet is `05/10`, `06/10` and so on up to `09/10`. None starts with a number greater than 12, so the rule reads them as month/day: May 10, June 10. It gets all 63 rows wrong and gives no warning. The rule is only right when the value isn’t ambiguous.

**B.** “We answered 4 of 6 requests, with a median of 25 minutes. The other 2 have been waiting for more than 40.” The two that are missing will come after the 40, whatever their time turns out to be. In order, the third is 30 and the fourth is 40: the median of all six is (30 + 40) ÷ 2 = **35 minutes**. You can know it even though nobody has answered them: the two middle values are already there.

**C.** One possible answer: “That week, people who complained and got a reply waited a median of 85 minutes. Of 16 complaints, one was never answered. On the morning we watched, the office was checking two systems by hand. We don’t know in how many of these 16 the answer was already in one of them.” It’s also fine to point out that it’s a single week, or that we don’t know whether anyone stopped buying. Naming a tool isn’t.
