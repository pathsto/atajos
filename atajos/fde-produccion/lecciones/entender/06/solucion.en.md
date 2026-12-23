---
original: 28d705ce5956
---
This is one possible answer. Use the list at the end to check yours, even if it took a different route.

## One possible page

**Problem.** The club has 3 × 4 × 5 = 60 slots. Last week 15 sat empty: 6 with no booking, all at 23:00, and 9 that were booked and nobody came. Those 9 are 16.7% of the 54 bookings. Meanwhile, 14 requests were turned down. This is a single week.

**Money.** No-shows left 9 × 24,000 = **216,000 pesos** uncollected. The requests turned down could have recovered at most 5 × 24,000 = **120,000**. That assumes the 5 no-shows would have given notice in time and the 5 people on the list still wanted to play.

**First version.** The day before each booking, the front desk sends a fixed text: “Are you coming tomorrow at 21:00? Reply YES or NO.” If someone says no, the desk offers the slot to whoever is on the list for that time. That’s about 54 confirmations a week, 54 minutes, plus the messages to people on the list.

- *Out:* charging a deposit, filling 23:00, canceling when there’s no reply.
- *Data:* the booking notebook and the list of requests turned down.
- *Model:* not needed. A person reads any unclear reply. If volume grew, you could try a model that classifies them, with an eval (the same cases, with their expected answers, for every version) and without permission to release slots.

**How we’d know.** Two weeks, with the same records. I measure no-shows without notice over bookings, slots released and slots filled again. The bet is to go from 9 no-shows a week to 6 or fewer. I stop the trial if we give away a slot that someone had confirmed. Two weeks won’t let me separate the effect of the message from a slow week.

**Risks.** Phone numbers were collected for bookings: I use them only for that and don’t share the list. Releasing a slot by mistake leaves a group at the door: a slot is released only on a clear “no,” and a person does it.

**First question.** “When you turn a request down, do people make other plans or would they come if you called the day before?” The 120,000 depends on that.

## Check your work

- I told the 6 unbooked slots apart from the 9 no-shows. They’re different problems: the people turned down didn’t want 23:00.
- The 120,000 appears as a maximum and I say what it assumes. I didn’t treat all 14 rejections as recoverable.
- The first version fits in two weeks and says what’s out and how much work it adds for someone.
- I justified using or not using a model by what’s needed, not because they asked for one.
- My measure compares with last week and can come out badly.
- I named a failure that stops the trial and two risks to people or their data, each with what I’d do.
- I separated what’s in the data from what I assumed, and my question for the committee is about one of those assumptions.
- Someone else pointed to a sentence on the page, or I picked three at random, and I could show which data it comes from, or say that I assumed it.

**What would make another answer acceptable.** Starting with a deposit tackles all 9 cases, including the 4 with nobody on the list. It works if it acknowledges the president’s fear, tries it on some of the slots and measures whether bookings drop. Starting with 23:00 works if it first finds out whether anyone wants to play at that time. An assistant that answers messages has to explain what it does better than the fixed text and what happens when it misunderstands.

If you missed two or more points, pick one, fix your page and read it again tomorrow with the list covered.
