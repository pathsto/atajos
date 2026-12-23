---
original: c6f21435d35b
---
# The same run, twice

- **What you need:** steps 1 and 2 complete, and having used `INSERT`, `SELECT` and `UPDATE` in SQL before.
- **What you’ll have done:** a SQLite database you can load again without it changing, and the problem sentence with its cause.
- **Time:** between 90 minutes and 2 hours, not measured.

The office pays the driver for every visit where nobody was home. Monday’s first notice is one of those: E-501, nobody home, P-306. The app sent it twice. If the program adds one visit per notice, it pays for two. This app isn’t an odd case: Stripe, which processes payments, warns that the same notice can arrive more than once and in a different order, and suggests storing the identifiers you’ve already processed.

And there’s another repeat that’s harder to see: you. You’ll run the import again because the power went out, because a corrected file came in or because you don’t remember whether you already ran it. Being able to repeat something without changing the result is called **idempotency**.

## Write down what you’ve processed

Every notice has an event number, and the `eventos` table uses it as its primary key: it won’t accept two the same. In SQLite you can ask for the insert to do nothing if it was already there:

```sql
INSERT INTO eventos (...) VALUES (...) ON CONFLICT (evento) DO NOTHING
```

`rowcount` says how many rows went in, 1 or 0. That tells you whether the notice was new.

The `visitas_a_pagar` table (visits to pay) has no key to protect it. That’s on purpose: it shows whether your code pays twice.

## The two writes, together

A “nobody home” notice writes to two tables. Imagine the power goes out between one and the other.

- If `eventos` was already saved, when the program comes back it sees E-501 as processed and skips it. The visit is never paid.
- If the visit was saved first, another one is added when it comes back. It gets paid twice.

The way out is a **transaction**: both writes stay, or neither does. In Python, `with con:` commits when the block ends and undoes everything if there was an error inside.

```python
with con:
    ...  # store the event
    ...  # if it's new and it's "ausente", add the visit
```

A transaction covers tables in the same database. It doesn’t reach a WhatsApp message that has already gone out.

## What gets rebuilt and what adds up

The `situacion` table, with the status of each order, is deleted and rebuilt from `eventos` on every run. That’s why the order of arrival doesn’t matter. `visitas_a_pagar` adds up one at a time, and there each notice has to count only once.

To go further: Python’s `sqlite3` documentation explains how `with con:` commits and rolls back, SQLite’s UPSERT page explains what `ON CONFLICT` does, and Stripe’s explains what to do about repeated notices. The links are in the [sources](../../../recursos.json).
