---
original: fd146a6ce31e
---
**1. Totals.** A gets 8 + 5 + 4 + 2 = 19 right, or 76%. B gets 10 + 7 + 3 + 3 = 23, or 92%. C gets 9 + 6 + 5 + 2 = 22, or 88%.

**C** goes out. It clears 21 and has no serious failures. B has the best average and stays out because of two serious failures. A misses the minimum and has a serious one as well.

**2. Dropping cases.** No. The no-notice cases are exactly where a mistake makes someone believe their order arrived. They were chosen before seeing the result, and removing them because they fail makes the test say what we want to hear. The cases for the next eval are open to discussion, before running it and for every version.

**3. What the sample tells you.** At 2% there would be 200 × 0.02 = **4 serious failures per month**. A test of 25 would miss all of them about 60% of the time.

- I can claim that C met the rule on these 25 cases.
- I can’t claim that C makes no serious failures or that its true success rate is 88%.

That’s why the pilot keeps approval on every message. The office writes down each serious failure it stops, and that record feeds the next eval.

**4. Before changing the version.** Run all 25 cases, because fixing one reply can break another, and add cases that weren’t used for the fix. Apply the same rule, with the minimum adjusted to the new total in advance.
