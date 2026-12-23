---
original: f4295a715ad0
---
# Part one: your code

1. Look at the tables in [esquema.py](../../../proyecto/comun/esquema.py).
2. Fill in `guardar_pedidos` (store orders) in `base/paso3_guardar.py` and run `python3 probar.py 3`: one of the four tests should already pass. It’s a good place to stop.
3. Fill in `procesar` (process) and run the tests again. One of the four tests interrupts the write halfway and processes the notice again. If only that one fails, your two writes aren’t in the same transaction.
4. Run `python3 ver.py 3 --en`, which imports everything twice and compares the tables.

**Stopping point.** With all four tests passing, you can carry on another day.

# Part two: break it on purpose

In `procesar`, add the visit whenever the notice is “ausente”, without checking whether it’s new. Write down how many visits you expect after the first run and after the second. Run `ver.py 3` and compare. Put it back.

# Part three: with the result in front of you

**A.** Step 2 left 6 orders with the status “nobody home”. Here there are 7 visits to pay. Is one of them extra? Find out which one before you answer.

**B.** `ver.py 3` ends by counting the 16 complaints by the backing of their order. Use that to complete the problem sentence you rewrote in step 1.

# Part four: decide

**C.** A fictional clinic sends appointment reminders. The program sends the message over WhatsApp and then records “sent” in its database. Sometimes it’s interrupted between the two. What happens when it runs again? And if it records first and sends afterward? Pick an order for this case and say when you’d pick the other.
