---
original: 0d1221438b79
---
Imagine paying for a ticket just as your connection drops. The screen keeps spinning. Sketch two stories that fit that screen. In one, the request never arrived. In the other, the server completed the payment and the reply got lost.

How can the ticket office try again without knowing which story is true?

## One key per operation {ejemplo}

Before sending anything, the ticket office creates and stores a unique key for this payment. It sends the key in the `Idempotency-Key` header of its POST request to Stripe. If the connection drops, it repeats the request with the same parameters and key.

In API v1, once Stripe saves the result of execution, it can return it again for that key, even if it was an error. If the original request never arrived, the retry can run for the first time.

## When to try again

**Idempotency** lets you repeat an operation without multiplying its effect. Stripe recommends progressively longer waits with some random variation so that clients don’t all come back together.

Keys have a limited lifetime. If a long time has passed, check the payment status before acting. For a different purchase, generate a fresh key.

## Takeaway {llevarte}

==The key identifies the intent to pay.== Generating it inside each attempt loses the clue the server needs to recognise retries.
