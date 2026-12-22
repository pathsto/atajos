---
original: c6bbf1dada13
---
# The last delivery

A fictional cooperative offers shipment tracking. Its monthly target requires at least 99.8% of valid queries to return the correct status. The contract takes 100 pesos off a 900-peso bill if the indicator drops below 99.7%. The cooperative freezes routine changes when the budget runs out. Verified urgent fixes are exempt.

The month closed with 5,000 valid queries. Before the incident there were 3 incorrect replies. During the incident 8 queries got no reply and 2 returned the wrong status. All others were correct. These groups don’t overlap.

| Time | Record |
|---|---|
| 16:00 | Both branches install catalog R4 with zone Z missing. The importer checks only that the file opens |
| 16:02 | The simulated issuer records a voucher worth 25 for shipment E7 with key H7. The reply goes missing |
| 16:04 | The same request with H7 returns voucher W1 |
| 16:09 | Both branches restore R3 and display correct statuses again |

The issuer retains keys throughout the case and returns the recorded voucher when the same request is repeated. The month ends just after recovery. A logo change and an untested urgent importer fix are waiting.

Write the closing report. Include the balance, the bill, a decision on each change at closing time, the effect on E7 and an explanation of the incident. Leave a reproducible test with conditions for stopping it and for accepting the fix.
