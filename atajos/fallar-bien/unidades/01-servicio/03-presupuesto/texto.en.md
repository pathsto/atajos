---
original: 788a778c900e
---
A fictional service aims for 99.9% availability over a 30-day month. We measure the time it’s available. Before doing the maths, guess whether a full hour of downtime fits within that allowance.

## From a percentage to minutes {ejemplo}

The error budget is the fraction left over once you account for the target. Here it’s 100% − 99.9% = 0.1%.

The month has 30 × 24 × 60 = 43,200 minutes. Multiply by 0.001 and you get 43.2 minutes. An hour would put you over budget.

If the target covered requests instead, a million requests would allow a thousand failures. How many minutes would that be? You’d need to know how traffic was distributed to even attempt the conversion.

## Decide before the outage

Agree on which changes can proceed if you run out of room. The sample policy in Google’s SRE workbook pauses routine releases when the service misses its objective and allows exceptions for emergencies and security fixes.

Where would you put a change to the colour of the checkout button? What about an urgent repair?

## Takeaway {llevarte}

==Subtract failures in the same units as the target.== A budget helps people make decisions when everyone knows the rule in advance.
