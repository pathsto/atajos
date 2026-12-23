---
original: 8594942e0aa6
---
# The code

The part that decides is at the end of [paso2_unir.py](../../../proyecto/solucion/paso2_unir.py):

```python
posibles = [p["pedido"] for p in pedidos
            if p["cliente"] == a["cliente"] and p["fecha"] == a["momento"][:10]
            and situaciones[p["pedido"]]["estado"] != "entregado"]
for n in posibles:
    if len(posibles) == 1:
        situaciones[n].update(estado=a["estado"], respaldo="inferido", momento=a["momento"], evento=a["evento"])
    else:
        situaciones[n].update(estado="por confirmar", respaldo="sin resolver", momento=None, evento=None)
```

By this point all the notices with a number have been applied. The order matters: a confirmed notice further down the file may leave just one possible order.

This is what the week’s data gives:

```text
ORDERS BY BACKING
  confirmed     nobody home      6
  confirmed     delivered       46
  inferred      delivered        1
  unresolved    to confirm       2
  unresolved    no notice        5
```

That’s 52 confirmed and 8 to look at. The inferred one is P-323. Whoever uses it has to know that the office may also have forgotten to enter another order, and that the data doesn’t rule that out.

The solution picks the most recent time. If two different notices for the same order had the same time, it would pick one without saying so. That doesn’t happen in this data. In a real system, you settle that tie by checking the source system.

# Break it on purpose

“Nobody home” goes from 6 to 7 and “delivered” from 46 to 45. The total is still 60, so a check on the count doesn’t catch it. It’s P-341, from C-19, who asked that afternoon: “You didn’t find me in this morning. Did you come back?” You’d have said no, with the order already delivered.

# Decide

**A.** The confirmed ones that day are P-325, 326, 328, 329, 330, 331, 332 and 335: 3 + 4 + 2 + 3 + 3 + 2 + 4 + 3 = 24 jugs. The notice without a number adds either P-333, with 4, or P-334, with 2. The total is **between 26 and 28**. Adding both would give 30 and count a delivery nobody reported. P-327 and P-336 have no notice, so they’re outside “according to the notices” and you mention them separately: that’s 6 jugs we can’t say arrived or not.

**B.** To C-19: “We have a delivery on record today at 11:00 and you have two orders, one for 4 jugs and one for 2. How many did they leave?” The answer tells you which of the two it was. I’d ask the driver too. To C-15: “Your order is for today and we have no notice from the driver. We’re calling them and we’ll write to you before 18:30.” A missing notice doesn’t prove the order didn’t arrive.

**C.** L-1, confirmed. L-2 and L-3, unresolved: B-2 could belong to either.

**D.** L-3 becomes confirmed. Only one possible book is left for B-2, so L-2 becomes **inferred**. Nobody touched L-2 and its backing improved, because the join is rebuilt from all the notices. If both had been stored as returned in the morning, the result would have been the same, by chance. If B-3 had never come, L-3 could still be at the member’s house and nobody would look for it.

**E.** “We’ve recorded the return of L-1 and of another book that wasn’t identified. We’re finding out which one it is. Did you return L-2, L-3 or both?”
