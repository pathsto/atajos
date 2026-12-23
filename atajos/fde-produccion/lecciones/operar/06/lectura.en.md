---
original: 9ce499aa4157
---
# “A bot that writes to everyone who doesn’t return things”

This is one of the course’s two final projects. Do one to finish; the other, [“The request changes halfway”](../../cliente/09/lectura.en.md), can wait for later. If you’re following the app’s order, do the stage “Using it with a customer” first and come back here to finish.

A fictional tool library lends drills, ladders and sanders to people in the neighborhood for seven days. The coordinator writes to you:

> People return things late or not at all. Every Monday we send reminders by hand and people get angry. We want a bot that writes to everyone who doesn’t return things, on its own. Here’s what we have. Today is Monday, November 16, 2026.

- **What you need:** to have worked through a similar case from start to finish. This one has no steps.
- **What you’ll have done:** a program that solves the case, the recommendation for the coordinator and your own list of what you checked.
- **Time:** between 4 and 6 hours, over two or three sessions. That’s an unmeasured estimate.

## The files

They’re in `proyecto/segundo/datos/`.

| File | What it is | What the person who enters the data confirmed |
|---|---|---|
| `prestamos.csv` | The loan spreadsheet: loan, member, tool, date out, date due | Dates are day/month/year. A loan is due at the end of the day shown. Every loan has its own number |
| `buzon.jsonl` | The return box’s readings | Times are in UTC, marked with a `Z`. Local time is always three hours earlier |
| `recordatorios.csv` | The reminders already sent, by hand | Times are local |

This time you also read the files yourself. [datos.py](../../../proyecto/comun/datos.py) has an example of how to open a CSV and a JSONL.

They told you three more things about the box:

- It may send the same reading more than once.
- When a volunteer corrects a reading, another one comes out with the same number and a higher `revision`. The highest one counts. It doesn’t always arrive last.
- Sometimes it can’t read the loan number and records only the type of tool. These files never have two readings like that for the same type.

## The contract

Your program goes in [resolver.py](../../../proyecto/segundo/resolver.py), which explains what it has to return. The tests look at the result with five sets of data, so getting the ones in the folder right isn’t enough.

Three definitions, so we mean the same thing. **Outstanding** (`pendiente`) means no reading says it came back. **Unresolved** (`sin resolver`) means there’s a reading that could belong to this loan or to another. A loan is **possible** for a reading without a number if it’s for that type of tool, it had already gone out that day and it has no confirmed return.

## What we’re not telling you

What problem is behind the request, whether a model is needed, which failure would be serious and what the coordinator should do on Monday. That’s part of the job.
