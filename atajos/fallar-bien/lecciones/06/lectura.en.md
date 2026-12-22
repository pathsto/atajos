---
original: 1079990edb93
---
# Two instances running and nobody can book

Our fictional ticket office handles bookings with three instances, or running copies of the service. Two can handle the usual demand. But all three read the show list from a single location. If that data disappears with the first instance, two green lights tell you little about sales.

In 2011 Netflix described how Chaos Monkey randomly disabled production instances during business hours with engineers standing by. The principles of chaos engineering call for defining normal behavior, comparing it with the outcome of a change and limiting harm. **Run this exercise on paper** with fictional bookings and no connections to real services.

## Write down the prediction before looking at the data

Use two independent, isolated environments with the same starting data and load. Leave the control alone. Only the experimental group loses an instance. Each batch contains 20 valid requests for different seats. A success requires a confirmed booking recorded exactly once.

This test requires at least 19 successes per batch in each environment. If either drops below 19, stop before the next batch. A duplicate stops the test immediately. The team can bring the instance back and restore the starting data. Cancel the test if recovery is unavailable.

| Batch | Control | Experimental | Duplicates |
|---|---:|---:|---:|
| Baseline | 20 | 20 | 0 |
| One instance down | 20 | 17 | 0 |
| After restoration | 20 | 20 | 0 |

In the second batch the experimental group dropped to 17 out of 20, or 85% against 100% in the control. Three confirmations were missing. Stop there. The last batch checks recovery with all three instances present.

## What you learned and what remains open

The result contradicts the prediction for that load and that instance. To investigate whether the shared list disappeared, look at the data each failed request asked for and the response it received. Resource exhaustion could produce the same counts. Restoring service leaves that question open.

Try changing one cell. If the control had also scored 17, the experiment would still stop. The comparison is now weaker because behavior also changed in the untouched environment. Check the test data and load before attributing the drop to the missing instance. Even a perfect batch tells you little about losing two instances.
