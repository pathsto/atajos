---
original: dc77d0110b64
---
# Testing it alongside the real work

- **What you need:** paper, a calculator and to have read “Working when you’re not there”.
- **What you’ll have done:** the results of a test read case by case, and a written decision: it goes ahead or it doesn’t.
- **Time:** about 70 minutes. That’s an estimate we haven’t measured yet.

The fictional delivery business’s assistant passed its tests. You chose those cases. What will it do with the ones that come in next Tuesday?

There’s a way to find out without putting anyone at risk: **shadow mode**. The program receives the real cases while the office works as usual. Nobody uses its answers. Afterwards you compare them with what the person did and with what turned out to be right.

“Working when you’re not there” makes it the first step. Here you’ll prepare one, read it and decide.

## First, the sheet

The criteria are written **before building**, along with the scope. If you write them after seeing the results, there’s always a way to make them good enough. They can be adjusted after the first experiments. They’re fixed before the shadow run starts, and if anyone changes them, the test starts over.

| Question | At the delivery business |
|---|---|
| Which error must never happen? | Saying something was delivered without a notice to back it |
| How often does it have to be right? | At least 5 out of 6, and at most two cases fewer than the office |
| What counts as a failure? | A wrong answer, and also no answer |
| How many cases, and of what kind? | 32 complaints in a row, from every zone |
| Who decides? | The owner, with what Olga and you show her |
| When do you go back? | After a single error of the kind that must never happen |

The numbers come from a conversation about this work. No percentage suits everyone.

## Three precautions while it runs

**It uses what was known at that moment.** If you run the cases at night, the program sees notices that arrived in the afternoon. The office didn’t have them. It will look better than it is. Run each case as it comes in, or keep a copy of the data with its time.

**The people working don’t see the answer.** If Olga sees it, she may copy it, and you’re no longer comparing two independent pieces of work.

**It does nothing.** The program’s account can’t send or write. It only saves what it would have answered.

## Agreeing isn’t being right

Suppose that in 32 complaints the program and Olga agree on 26. Olga and you call the driver to find out what had happened in each one:

| | Cases | The program was right | Olga was right |
|---|---|---|---|
| They agree | 26 | 25 | 25 |
| They differ | 6 | 2 | 3 |
| **Total** | **32** | **27** | **28** |

In one of the 6, neither was right. And in one of the 26 where they agree, both made the same mistake. If you’d looked only at the differences, you’d have missed that one.

What the person did is a reference, not the truth. You have to find out what was right from other data. If you can’t check them all, check every difference and a random sample of the agreements.

Look at groups as well: a good average can hide a zone where it always fails. And count the cases with no answer. If you leave them out, the program improves every time it goes down.

Against the sheet above, the program only just makes it: 27 out of 32, when 5 out of 6 is 26.7. That’s one fewer than Olga, and there was no error of the kind that must never happen. It can go up one step, to drafts that Olga approves.

## What a shadow run doesn’t show

**Rare errors.** Not seeing a serious one in 32 cases doesn’t prove it can’t happen. If it happened in one of every 20, the probability of not seeing it in 32 cases is 0.95³², about 19%. That’s why you need a way back even if the test goes well.

**What people do with the answer.** Nobody used it. You don’t know whether they’ll read it or whether it will save time. That starts to show at the next step.

At the end there are three ways out: it goes up a step, it’s corrected and repeated, or it’s dropped. Repeating takes new cases. If you make corrections by looking at the 32 and measure again with the same ones, you’re measuring how well you memorized them.

## What others say

A hospital tested a model this way. It looks at ultrasound scans and predicts which babies have an obstructed kidney. With the development data, a measure of how well it tells cases apart gave 0.90, where 0.50 is a coin toss. In the silent trial it dropped to 0.50. They found the causes, made corrections, and it came back to between 0.85 and 0.91. It’s a single case, told in 2022 by the people who did it.

Neal Lathia, who worked with models in production, wrote in 2020 that shadowing showed him a model’s quality within days, and he points out that it doesn’t say whether the business improves.

Anthropic, which sells models, recommends agreeing on the criteria in writing before building, running alongside the real process and having people who know the work grade both. It speaks from projects with large companies. In a small business, collecting the cases can take weeks, and one person may have to grade everything.
