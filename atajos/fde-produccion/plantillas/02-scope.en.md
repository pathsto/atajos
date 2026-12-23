---
original: 4d89c63ce03c
---
# Two-sided scope sheet

**When:** the stage of understanding the request, before building.
**Don’t use it** if you haven’t watched or measured the work yet: go back to the [first meeting](01-primera-reunion.en.md).

The **scope** is the deal about what this version will do. The sheet puts what you do on one side and what the customer does on the other, in the order it will happen. If a cell is empty, ask: the deal may have only one side.

```markdown
# <project> · version <n> · <date>

| Moment | Our part | Your part |
|---|---|---|
| To get started | <hours and pace> | <what you enable, who, what day> |
| With each <case> | <what the system does> | <what a person does> |
| Never | <the harm we won’t accept> | <what doesn’t get skipped> |
| Not for now | <what was requested and can wait> | <how it keeps getting done> |
| To know if it worked | <measure: today and where we want to get> | <what you tell us if it was unusual> |

The math: <hours> ÷ <hours a day> = <days>, from <the day it’s enabled>.
It ends on: <date>
Read it and said yes: <name, date>
```

## Complete example

Fictional case: a workshop repairs appliances. Elvira owns it, Tomás works the counter and Nora keeps the spreadsheets. On Tuesday the 2nd, 18 of 30 calls asked whether an appliance was ready.

**Repair status · version 1 · Wednesday, March 3, 2027**

| Moment | Our part | The workshop’s part |
|---|---|---|
| To get started | 36 hours, at 6 a day | Nora enables read access to the spreadsheet and requests the messaging account for first thing on Monday the 8th |
| With each repair | Show the status from the technician’s note (14 h) and prepare a message (10 h). Send it once approved (6 h) | Tomás reads the message and approves it |
| Never | Say “ready” unless the technician noted that it was tested | Approve without reading |
| Not for now | Answering the phone with AI, quotes, payments | Tomás keeps taking the calls |
| To know if it worked | Count status calls. There were 18 on Tuesday; we’re aiming for 9 or fewer a day, on average | Tell us if a week was unusual, because of a holiday for example |

**The math:** 14 + 10 + 6 + 6 of trial with Tomás = 36 hours. 36 ÷ 6 = 6 days, from Monday the 8th. It ends on **Monday, March 15**. If access comes a day later, it ends on Tuesday the 16th.

**Read it and said yes:** Elvira and Nora, March 4.

*“Answering the phone with AI” is on the sheet because it was the original request. Without it, someone would expect it on the 15th.*
