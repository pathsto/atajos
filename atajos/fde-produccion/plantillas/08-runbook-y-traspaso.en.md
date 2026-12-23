---
original: 517b50a36f1a
---
# Runbook and handover

**When:** the stage of handing over and running, before you leave.
**Don’t use it** as a full manual for the system: a runbook resolves one situation. If you have three situations, write three.

The first part is for whoever is on duty. The second is filled in once, with the person taking over. Try both with someone who didn’t write them. If there’s nobody, follow them yourself another day, using only what’s written.

```markdown
# Runbook · <what you see when it happens>

1. **Recognize it:** <what you see and where>
2. **Look after people in the meantime:** <how to work without this>
3. **Look:** <what to compare. If it’s A, step 4. If it’s B, step 6>
4. **Do:** <one action, how many times, how long to wait>
5. **Check it with a piece of data:** <what has to match what>
6. **Ask for help:** <whom, with what information>

Don’t: <the action that makes things worse>
Tried by <name> on <date>. Got stuck on: <…>

# Handover

In charge: <name> · Backup: <name> · From: <date>
What to look at every week: <…>
Access received / access removed: <…>
Known failures: <…>
How to switch it off without breaking the work: <…>
What you can still ask us for and until when: <…>
```

## Complete example

Fictional case: an appliance repair workshop has a screen with the status of each repair. The system prepares a message and Tomás, at the counter, approves it. Nora keeps the spreadsheets.

A **runbook** is a guide to resolving a known situation without calling whoever built the system.

**Runbook · The screen shows old statuses**

1. **Recognize it:** the top says “Updated more than 30 minutes ago.”
2. **Look after people in the meantime:** answer from the spreadsheet. If the note isn’t enough, ask the technician. Don’t send messages from the screen.
3. **Look:** open the spreadsheet. If it doesn’t open, the problem is the spreadsheet: go to step 6. If it opens, continue.
4. **Do:** press “Read again” once and wait two minutes.
5. **Check it with a piece of data:** pick the latest note in the spreadsheet. It has to look the same on the screen. If it isn’t there, go to step 6.
6. **Ask for help:** call Nora with the time shown on the screen and that repair’s number.

**Don’t:** delete rows and enter them again.

Tried by Lucio, a technician, on Tuesday, March 23, 2027. He got stuck on step 5: he couldn’t tell which note was the latest. We added a “time” column to the spreadsheet.

**Handover**

- **In charge:** Nora. **Backup:** Tomás. **From:** Monday, March 29.
- **Every week:** count one day’s status calls and read five sent messages.
- **Access:** Nora received both accounts. Ours are removed on Friday, April 9.
- **Known failures:** notes about two appliances. They stay at “no status” and Tomás asks.
- **How to switch it off:** stop sending. The spreadsheet keeps working by itself.
- **What you can ask us for:** fixes for failures until April 9. New work is a separate conversation.

*Source: for more on what goes in a runbook, see AWS’s page [Use runbooks to perform procedures](https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/ops_ready_to_support_use_runbooks.html).*
