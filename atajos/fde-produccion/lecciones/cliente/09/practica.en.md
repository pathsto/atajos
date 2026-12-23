---
original: b83331808053
---
## Session 1. Before building (120 to 150 minutes)

Tuesday, November 2, 2027. Irene, who owns a fictional campsite, writes:

> “We take forever to answer emails and we lose people. We want an AI that answers everything and confirms bookings on its own. We open on Saturday the 27th and I need it running on Monday the 22nd.”

You went to watch. These are your notes:

- Bruno answers the emails. Pía keeps the accounts.
- A booking is confirmed once the **deposit**, the payment in advance, has arrived. Pía looks at the bank on Tuesdays and Fridays.
- Bruno says: “What they ask most is whether there’s space.”
- Pía says: “I can export the list of deposits received every morning. It takes five minutes. I’m not giving out the bank password.”
- Emails include a name, a phone number and sometimes the car’s plate.
- Bruno exported a week of emails, without personal data: [consultas.en.csv](../../../simulaciones/04-caso-completo/consultas.en.csv). A forwarded email appears twice with the same `id`. If `answered` is empty, it still had no reply when exported.

You can work **6 hours a day**, Monday to Friday, from Monday the 8th.

| Piece | Hours |
|---|---:|
| A. Read the email and prepare a draft | 14 |
| B. Show which spots are free | 8 |
| C. Read the deposit list Pía exports | 8 |
| D. Bruno approves with one click | 6 |
| E. Eval and trial with Bruno | 10 |
| F. Confirm bookings with nobody looking | 8 |
| G. Runbook and handover | 4 |
| H. Log in to the bank account | 16 |

A and E are always needed. G isn’t negotiable.

**Hand over:** `problem.md`, with a number that comes from the file; `scope.md`, with its date; and `access.md`, with the minimum permission for each thing.

To measure the wait, use the **median**: sort the waits and take the middle one. Try it with all the emails, then split them by `topic`.

If you can’t open the file in a spreadsheet, open it as text: it has 26 rows.

**First break,** once `problem.md` is done: to pick it up again, that document, your notes and the hours table are enough.

**Second break,** at the end of the session: to pick it up again, read only your three documents. If that isn’t enough to carry on, something’s missing from them.

## Session 2. The change (90 minutes)

With your three documents closed, open [what happened on Thursday the 11th](../../../simulaciones/04-caso-completo/cambio.en.md). It has the version they accepted, the messages and your sheet for the meeting.

**Hand over:** `agreement-2.md`, a message for Irene, Bruno and Pía. It has to be enough for someone who wasn’t there to know what changes, what stays the same and who does what.

**Break.** To pick it up again, `agreement-2.md` is enough.

## Session 3. Before you leave (90 minutes)

**Hand over:**

- `eval.md`: eight cases with the expected answer, the rule for going out and which failures are serious. At least two cases have to come from something that happened in sessions 1 and 2.
- `runbook.md`: Pía is ill and today’s deposit list didn’t arrive. Bruno is on his own. Below it, three lines: who answers questions, who maintains it and who decides, with hours and a stand-in. Anything the case doesn’t say goes in as a question for Irene.

Give the runbook to someone else and ask them to say out loud what they would do. Don’t help. Fix it wherever they get stuck. If there’s nobody, ask the same of an AI assistant that only gets the runbook, or wait a day and follow it yourself to the letter.

## Criteria

1. The problem’s number can be worked out again from the file, and it says which rows you left out.
2. The hours in the scope and in the second agreement add up and lead to their dates.
3. No account gets a permission it doesn’t use, including after the change.
4. In the meeting you asked what the new date was for before offering a way out.
5. The second agreement says what happens on Wednesday the 17th and who does it.
6. No booking is confirmed without someone having seen the deposit.
7. What they asked for and isn’t in is written down.
8. The eval’s rule is written before the results.
9. The runbook could be followed using only what’s written: another person, an assistant or you on another day tried it.

**Essential: 2, 3, 5 and 6.** If one is missing, fix it before you go on, even if you meet seven.

With seven or more, compare with the solution and choose what to improve. With fewer, first redo the document the others depend on.
