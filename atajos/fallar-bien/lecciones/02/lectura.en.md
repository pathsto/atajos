---
original: ea565b2aabf2
---
# The missing ticket

Someone at the door of our fictional theater holds up a blank screen. The on-call engineer finds an HTTP 200 in the logs. The server reported success. Is it safe to close the investigation?

Follow the ticket all the way to the door. A server can deliver an empty page or a ticket for the wrong show. To measure what matters to the person waiting outside, compare what arrived with what they bought. Google’s chapter on service levels separates three decisions we’ll make here.

## Set the counting rules before looking at the results

Count every download request for a valid purchase, including requests that time out. Each retry counts as another request. A success means the correct ticket reaches the device in **5 seconds or less**, measured from the moment the user requests it. Here’s the entire log for a trial month.

| Group | Valid purchase | Outcome | Requests |
|---|---|---|---:|
| A | Yes | Correct in 2 s | 995 |
| B | Yes | Correct in 5 s | 3 |
| C | Yes | Wrong show in 1 s | 1 |
| D | Yes | No response | 1 |
| E | No | Purchase canceled | 4 |

Cover the last column and pick the groups that belong in each part of the fraction. E was already ineligible when the request went out. D counts even though the server never replied. A log of responses alone would miss that failure.

## Three decisions about the same month

- The **SLI**, or service level indicator, measures what happened. We got 995 + 3 correct tickets on time out of 1,000 valid requests. That’s 99.8%.
- The **SLO**, or service level objective, sets the internal target. The team wants at least 99.9% each month. It needed 999 successes. Investigate both C and D even though fixing either one would have been enough to hit the target.
- The **SLA**, or service level agreement, sets terms with the theater. This fictional contract gives the theater a discount if the same monthly indicator falls below 99.5%. This month the theater pays the full bill.

Count any file that arrives on time and C passes. The dashboard reads 99.9%. The team closes the incident while someone is still outside with a useless ticket.

## Test the boundary

Go back to group B. Change “5 seconds or less” to “under 5 seconds.” What happens to the bill? You lose three successes and end up at 995 out of 1,000. The discount kicks in below the threshold. At exactly the threshold the full charge still applies. Write both boundaries in words before turning them into code.
