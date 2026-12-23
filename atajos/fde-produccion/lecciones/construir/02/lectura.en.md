---
original: 1144122c9491
---
# Two orders and one delivery

- **What you need:** `paso1_mirar.py` complete. If you haven’t done it, copy the one in `solucion/`.
- **What you’ll have done:** `paso2_unir.py` with its tests passing, and a list of the 8 orders someone has to look at.
- **Time:** between 90 minutes and 2 hours, not measured.

On Wednesday the 7th, customer C-19 has two orders: P-333 and P-334. At 11:00 the app reports that something was delivered to them, with no order number. At 13:30 they write: “I ordered twice for today and I don’t understand what arrived.”

The program could assign the delivery to the first one. The table would have no gaps and the office would state something nobody knows. In this step every order comes out with its **backing**, which says where what we know comes from.

| Backing | When | What you can tell the customer |
|---|---|---|
| Confirmed (`confirmado`) | A notice carries that order number | What the driver recorded, and the time. If the customer says otherwise, you look into it |
| Inferred (`inferido`) | A notice with no number and only one possible order | “We have a delivery on record. Did you get it?” |
| Unresolved (`sin resolver`) | Several possible orders, or no notice at all | That we’re finding out |

“Confirmed” means the notice belongs to that order. It doesn’t prove the order arrived: M-03 wrote “I was home and nobody rang the bell”, and their confirmed notice says “nobody home”.

## A worked example, on paper

Another week, with three orders. The spreadsheet uses day/month/year and the app, month/day/year.

| Order | Customer | Date | Jugs |
|---|---|---|---:|
| P-101 | C-07 | 05/03/2026 | 2 |
| P-102 | C-12 | 05/03/2026 | 1 |
| P-103 | C-07 | 06/03/2026 | 2 |

| Event | Order | Customer | Date | Status |
|---|---|---|---|---|
| E-1 | P-101 | C-07 | 03/05/2026 | Delivered |
| E-2 | P-102 | C-12 | 03/05/2026 | Nobody home |
| E-3 | (empty) | C-07 | 03/06/2026 | Delivered |

Try to give each order its backing before you go on.

P-101 and P-102 are **confirmed**, because their notice carries the number. E-3 doesn’t. C-07 has two orders and only P-103 is for March 6, so P-103 is **inferred**. The office may have forgotten to enter another order, and the data doesn’t rule that out.

## Which orders are possible

A notice without a number gives the customer and the day. The possible orders are theirs for that day, minus the ones that already have a confirmed delivery: the same order isn’t delivered twice.

One marked “nobody home” is still possible. The driver may have come back later and forgotten the number. Ruling it out looks tidy and erases an explanation that may be the true one.

## Copies that aren’t copies

The spreadsheet has three repeated rows, identical to another one. Keep one. If two rows had the same order number and a different number of jugs, one of them would be wrong and the program can’t know which. That’s where it has to stop and show them. Keeping the last one is choosing without saying so.

## Which notice counts

P-341 has two different notices. In the file, the 15:30 one comes before the 09:20 one:

```text
{"evento": "E-542", "pedido": "P-341", ..., "hora": "15:30", "estado": "entregado"}
{"evento": "E-534", "pedido": "P-341", ..., "hora": "09:20", "estado": "ausente"}
```

If the program keeps the last one to arrive, C-19 shows up as not home with the order already in their house. What counts is when it happened.
