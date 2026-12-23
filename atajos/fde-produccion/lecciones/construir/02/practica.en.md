---
original: b300310fcc17
---
# Part one: your code

1. Fill in `sin_repetir` (no repeats) in `base/paso2_unir.py`. Run `python3 probar.py 2`: two of the seven tests should already pass. It’s a good place to stop.
2. Fill in `unir` (join). Do it in three rounds and run the tests after each: first the notices with a number, then the orders with no notice, and last the notices without a number. After the second round three pass. The other four need the notices without a number.
3. Run `python3 ver.py 2 --en`, which also uses your step 1. Before you do, write down how many orders you expect to be left unconfirmed.

If `ver.py` gives a total other than 60 orders, check that `unir` returns one row per order, even when there’s no notice.

**Stopping point.** With all seven tests passing, you can carry on another day.

# Part two: break it on purpose

Make `unir` keep the last notice in the list instead of the most recent one. Write down which line of `ver.py 2` will change and by how much. Run it. Then find out, using only the files in `datos/`, which customer you’d have given a wrong answer. Put it back.

# Part three: decide

**A.** The owner asks: “How many jugs were delivered on Wednesday the 7th?” Those are orders P-325 to P-336. Work out the minimum and the maximum, according to the notices, if every delivery was the complete order. You can do it by hand with `ver.py 2` and the spreadsheet.

**B.** That Wednesday C-19 writes: “I ordered twice for today and I don’t understand what arrived.” C-15, who is waiting for P-327, writes: “Are you coming today or not?” Write what you can tell each of them and what you’d find out first.

The rest happens somewhere else, with the same problem.

A fictional library records loans. On November 3, member S-8 had three books to return: L-1, L-2 and L-3. These notices come in from the return box:

| Notice | Book | Member | Time | Status |
|---|---|---|---|---|
| B-1 | L-1 | S-8 | 10:00 | Returned |
| B-2 | (empty) | S-8 | 10:01 | Returned |

**C.** Write the backing for each book.

**D.** In the afternoon someone finds L-3 on the shelf and enters notice B-3: L-3, S-8, 10:02, returned. How do the three stand now? What would have happened if the program had stored L-2 and L-3 as returned in the morning?

**E.** That morning, S-8 asks whether they still have anything to return. Write the reply in one or two sentences.
