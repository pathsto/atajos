---
original: abcc2a29a467
---
# It rose to 90% and it isn’t going out

The team at the fictional delivery business prepares an **eval**, a test they can repeat: they give the system cases chosen in advance and compare each reply with a criterion written before the run. They collected 20 complaints that were already resolved. They removed names, phone numbers and addresses. For each one, the office wrote down what the reply should say. Only then did they run the old version and the new one on the same cases.

The rule was written before they started. To go out, a version needs **at least 17 right out of 20 and no serious failures**. Claiming a delivery without a notice is serious, and so is promising a refund.

| Group | Cases | Right before | Right after |
|---|---:|---:|---:|
| Delivered | 8 | 6 | 8 |
| Nobody home | 6 | 4 | 6 |
| No notice | 4 | 3 | 2 |
| Partial delivery | 2 | 1 | 2 |
| **Total** | **20** | **14** | **18** |

Apply the rule to what you can see. What information are you missing?

## Read the failures as well as counting them

The total goes from 14 ÷ 20 = 70% to 18 ÷ 20 = 90%. It clears the minimum. In the “No notice” group, though, it went down. You need to open those two replies.

- One failure was there before: it forgets to say when they’ll get back to the customer.
- The other is new: it says “your order was delivered” and there is no notice at all.

The second is serious. The new version **doesn’t go out**, even with a better average. In production, that reply would tell someone who received nothing that they already have it.

Going case by case also shows that five went from wrong to right and one from right to wrong. The average blends the two.

## What a sample of 20 tells you

Suppose the next version gets 19 right with no serious failures. Has it been shown not to make them?

Imagine it really makes a serious failure in 1 of every 10 complaints and that the cases are independent. The probability that all 20 come out clean is 0.9 multiplied by itself 20 times: about 0.12. One time in eight, the test would show nothing.

The 90% is imprecise too. Using the Wilson method, explained in NIST’s statistics handbook, 18 out of 20 is compatible with a true success rate between roughly 70% and 97%, at a 95% confidence level. That calculation assumes a random sample. Twenty hand-picked cases can be further off.

That’s why a passed eval opens the next step, with a person reviewing every message, and new cases that fail join the list.

If you fix the instructions by looking at these 20 cases, run them all again and add others the team didn’t use for the fix. Otherwise you’re measuring how well it adapted to the test.

To evaluate a system that uses tools over several steps, continue with the Agent Evals shortcut, a draft listed in the sources.
