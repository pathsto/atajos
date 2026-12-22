---
original: 05b37fd00ca5
---
# Handing over an open decision

The fictional ticket office has restored the confirmation page. Two messages await the on-call team. “Can we release the new design?” and “What do we tell the person who paid and is still waiting?” The first answer depends on the budget and the risk of a repeat failure. The second requires tracing one purchase.

## Reconstruct the outage

The target requires page availability for at least 99.9% of a 30-day month. There were no earlier outages. Local policy freezes routine changes when the budget runs out. All times are on the same day.

| Time | Record |
|---|---|
| 14:00 | V2 ships with a required field missing. All three instances load the same file without validation. A total outage begins |
| 14:07 | The reply to a payment for 60 goes missing. The endpoint, parameters and key P9 are on file |
| 14:12 | One instance restarts. It reads V2 again and fails |
| 14:30 | The team restores V1. All three instances display confirmations again |

Before continuing, write down how many minutes the service lost. Restarting one instance never broke the outage. Three instances failing together don’t triple its duration either. The outage lasted 30 continuous minutes. The initial allowance of 43,200 × 0.001 = 43.2 minutes leaves **13.2 minutes**, or 13 minutes and 12 seconds.

## A handoff the next shift can use

> Policy allows routine changes. I’m holding the design until we verify that incomplete files get rejected. A repeat outage would exceed the remaining budget by 16.8 minutes. V2 triggered the incident. Loading a shared file without validation let all three instances fail. Restoring V1 brought the page back. Payment P9 still needs investigation.

Can you promise the caller a refund? The indicator tracks whether the page is available. The payment service keeps separate records. Check those records against the purchase. If the charge is already there, retrieve the receipt. If you need to retry the Stripe request promptly while the key is still valid, keep P9, the endpoint and the parameters. If the outcome remains uncertain, flag the purchase for review and avoid starting another charge.

## Rehearse before release

On paper, prepare an isolated replica running V1 with a payment simulator. Check that a test purchase displays its receipt. The publishing team submits the incomplete V2. Require a rejection with a reason and V1 still active on all three instances. Then submit a complete V3 and look for a new V3 marker on each instance.

The payments team simulates losing the reply after recording a charge for 60. A retry with the same key and data should produce the same receipt and leave a single charge for 60. Two identical replies alone wouldn’t verify what happened in the ledger.

If a confirmation disappears, V2 goes live or another charge appears, stop the test, save the records and restore the starting state. If V3 never appears, the fix still needs work even if V2 was rejected.
