---
original: e77ff63868ab
---
# What the data shows

There are 36 loans, with one repeated row in the spreadsheet.

| Status | Count |
|---|---:|
| Returned, confirmed | 25 |
| Returned, inferred | 1 |
| Outstanding, all overdue | 8 |
| Unresolved | 2 |

Of the 25 confirmed, 4 came back late. And the number that changes the conversation: of the **14 reminders** sent by hand, **5 were for tools that had already been returned**. Four people got them, because S-34 got two.

# One possible page

> **The problem.** Of the 14 reminders you sent, 5 were for a tool that had already been returned. The return was in the box’s records. It’s a single batch of loans, and we don’t know whether that’s where the anger comes from.
>
> **Recommendation.** Don’t set up a bot that writes on its own. It would do the same as today, faster. Let’s start with a checked list put together every Monday.
>
> **Today.** Write to the 8 outstanding: T-204, T-209, T-211, T-218, T-221, T-227, T-233 and T-236. Don’t write to T-207 or T-222: a pressure washer was returned without a number and it could be either one. Someone has to look on the shelf.
>
> **The text.** “Hi. We don’t have the return of the ladder that was due on the 14th on record. If you’ve already brought it back, let us know and we’ll correct it.” It’s a fixed text. No model needed.
>
> **What can’t happen.** Chasing someone who already returned the tool. Two things stop it: the program leaves unresolved cases out, and Marta, who coordinates on Mondays, reads the list before sending.
>
> **To go further.** Apologize to the 4 people who got them. Two of them, S-19 and S-04, have another tool outstanding: it’s better to say both things in one message. Next Monday, check how many reminders were wrong: the goal is zero. If it happens again, find out which readings are missing.

Marta is a made-up name for the example. In yours, put the person you chose, who still has to agree.

# The code

The whole solution is [solucion.py](../../../proyecto/segundo/solucion.py). These are its decisions.

**Revisions.** It keeps the highest revision of each reading. Processing each number only once, as with the delivery business, is wrong here: the first to arrive may be the mistaken one. L-706 said T-227 and the correction says T-201. With the first one, someone who hasn’t returned the tool would show up as having done so.

```python
if l["lectura"] not in lecturas or l["revision"] > lecturas[l["lectura"]]["revision"]:
    lecturas[l["lectura"]] = l
```

**The time.** Subtract first, then compare the day. If you compare the day in UTC, returns after 21:00 fall on the following day. With this data, late returns go from 4 to 7: three people who were on time would be listed as late.

**Confirmed goes first.** All the readings with a number are applied first. Only then do you look for possible loans for the ones without.

**Reminders and people.** The program returns reminder numbers. To know how many people got them, look up each loan in the spreadsheet and count the distinct `socio` (member) values.

**Inferred doesn’t accuse.** A reminder counts as wrong only if there’s an earlier confirmed reading.

Using SQLite, classes or one long function is fine too if the tests pass. A table helps if the import is going to run every day. For a weekly report that’s rebuilt from scratch, reading the files is enough.

# Three breakages to compare with yours

| What you break | What you see |
|---|---|
| Not subtracting the three hours | Late returns go from 4 to 7 |
| Keeping the last reading that arrived | Wrong reminders drop from 5 to 4 |
| Assigning the reading without a number to the first possible loan | “To check” is empty and there’s one more outstanding loan to chase |

The last one is the worst. It would write to one of the two people with the pressure washer, who may have returned it.

# If you reached another recommendation

You can defend automatic sending for the 8 outstanding if the text asks instead of demanding, if unresolved cases never get in and if someone answers for it. It also has to say how it’s stopped and what happens to whoever replies “I already returned it”. A model is justified if a task comes up that the fixed text can’t do, such as understanding those replies, and with an eval first.

If you missed two or more points on the list, choose one, fix it and read your page again as if you were the coordinator.
