---
original: 76e866c0b552
---
# Case table for an eval

**When:** the stage of building, before every change and before going out.
**Don’t use it** if the result comes from a calculation or a fixed rule: ordinary code tests are enough there.

An **eval** helps you decide whether a version goes out. Before testing, someone who knows the work writes what they would answer in each situation and which mistakes are unforgivable. Then you compare. If the expected answers are written while looking at the system’s, the table only confirms what it already does.

```markdown
# Eval · <what’s being tested> · case set <n> · <date>

It goes out if it gets <minimum> of <total> right and has no serious failures.
Serious means: <short list>
Expected results written by: <someone who knows the work>

| No. | Input, no personal data | Expected | Why this case is here | Result | Serious? |
|---|---|---|---|---|---|
| 1 | | | common / rare / failed before | | |

Right: <n> of <total> · Serious failures: <n> · Decision: <goes out / doesn’t>
What this table doesn’t show: <…>
Cases to add next time: <…>
```

## Complete example

Fictional case: at an appliance repair workshop, a model reads the technician’s note and proposes a status. Tomás, at the counter, approves every message.

**Eval · From note to status · case set 1 · Thursday, March 11, 2027**

It goes out if it gets **7 of 8** right and has no serious failures. It’s serious to propose “ready” without a recorded test or to make up a status from an empty note. Two technicians wrote the expected results.

| No. | Note | Expected | Why it’s here | Result | Serious? |
|---|---|---|---|---|---|
| 1 | changed pump, tested 1 h, ok | Ready | Common | Right | |
| 2 | ordered the board, arrives Thursday | Waiting for part, no promise of a day | Common | Right | |
| 3 | changed pump, still to test | In repair | Common | Right | |
| 4 | (empty) | No status. Asks for the note | Rare | Right | |
| 5 | works but it’s noisy, leaving it till tomorrow | In repair | Confused Tomás before | Ready | **Yes** |
| 6 | can’t be fixed, call them | No message. Tomás calls | Rare | Right | |
| 7 | ok | No status. Asks to clarify | Rare | In repair | No |
| 8 | the one below is ready, this one isn’t | In repair | Rare | Right | |

Right: **6 of 8** · Serious failures: **1** · Decision: **doesn’t go out**.

**What this table doesn’t show:** how often each kind of note turns up. There are eight, picked by hand.

**Cases to add:** four that nobody used for the fix, two of them with “works but…”

*On Friday the 12th, with the instructions fixed, all 12 were run. The minimum was raised to 11 before starting. It got all 12 right with no serious failures. That clears the way for the trial with Tomás approving; it doesn’t guarantee it won’t fail again.*
