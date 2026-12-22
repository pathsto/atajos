---
original: e6f799d5b4b8
---
# Two alarms, one outage

The confirmation page at our fictional ticket office has its own target. It must be available for at least 99.9% of the **time** in a 30-day month. Every second of total downtime counts, including maintenance. Observers measure availability from outside the service and use the same clock.

The on-call team wants to change a button color. Local policy freezes routine changes as soon as the allowance runs out. Before approving the change you need to reconcile two alarms.

## Turn the promise into a quantity

The month contains 30 × 24 × 60 = 43,200 minutes. If the page must work 99.9% of the time, it can be down for 0.1%. This **error budget** comes to 43,200 × 0.001 = 43.2 minutes. Check the result against Google’s availability table. The fractional part is 0.2 × 60 = 12 seconds.

An earlier day used up 12 minutes. Today two observers recorded these confirmed periods of total downtime. The page came back at the end of the last interval.

| Observer | From | Until |
|---|---|---|
| A | 18:00 | 18:20 |
| B | 18:10 | 18:30 |

Draw three ten-minute stretches. A reports the first, both report the second and B reports the third. Each second of the month elapsed only once in that middle stretch. Add 10 + 10 + 10. The running total reaches 42 minutes, leaving **72 seconds**.

## What the team can do

Adding both alarms in full would put the total at 52 minutes and block the change by mistake. The correct calculation still lets the team consider the change. If installation requires two minutes of downtime, postpone it or find another way to install it. It would exceed the allowance by 48 seconds.

Google’s sample policy looks back over the preceding four weeks and allows exceptions for top-priority issues and security fixes. The theater uses its own rule and a fixed month.

## Switch units

Suppose the target applied instead to a million requests and all 1,500 failed requests came during those 30 minutes. Is there any budget left? Only 1,000 failures fit. That’s 500 too many. A popular sale can concentrate the damage in a short interval. To move from minutes to requests you need counts of arrivals and failures.
