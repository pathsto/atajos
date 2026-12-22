---
original: 8872c7bebd9d
---
# When the response goes missing

You pay for a ticket and the screen keeps spinning. The fictional ticket office recorded the outgoing request but has no result. Two stories fit that silence. The request may have gone missing on the way out, or the server may have completed the payment before the reply was lost on the way back. Give up in the first case and the purchase stays pending. Start a fresh charge in the second and you could charge twice.

**Idempotency** lets you repeat an operation without multiplying its effect. To recognize the same intent after a failure, store a unique key with the purchase before the first send. Another instance can retrieve it if the first one goes down.

## Trace a simulator’s records

Stripe’s API v1 accepts the key in the `Idempotency-Key` header of a POST request. Once Stripe saves the status code and response body, repeating the same request with that key returns the stored result, even for a 500 error. Reusing a key with different parameters can trigger a mismatch error. If validation fails before execution begins, that result isn’t stored.

For this paper exercise we use abbreviated keys, one endpoint and one currency. The simulator keeps every key throughout the exercise. Each valid new operation records a charge and returns its number. Requests run in sequence, each finishing before the next begins.

| Send | Purchase | Key | Amount | What the client sees |
|---|---|---|---:|---|
| 1 | A | K1 | 40 | Reply lost on its way back |
| 2 | A | K1 | 40 | Receives C1 |
| 3 | A | K1 | 45 | Parameter mismatch |
| 4 | B | K2 | 40 | Receives C2 |

Cover the last column and keep two lists, results by key and actual charges. The first send associates K1 with 40 and C1. The second finds that result. The third tries to change the amount for the same operation and gets rejected. B is a separate purchase even though the price matches. You end up with two charges **totaling 80**.

## The cost of changing keys

Replace K1 with K3 on the second send alone. The simulator records another charge of 40 for A. Now there are three charges totaling 120. Waiting longer between attempts with fresh keys would cause the same damage.

In a real system, Stripe recommends increasing the delay between retries and adding random variation to spread the load. Set a retry limit. If a stored error keeps coming back, reconcile the order with the provider’s records before deciding. A 500 alone leaves the outcome uncertain. API v1 keys can be removed once they’re at least 24 hours old. After removal, reusing the same key can start a new operation.
