---
original: d5996a00f70e
---
# Friday afternoon, no model

- **What you need:** steps 1 to 5 complete. Step 5 is only needed for all the tests to pass together.
- **What you’ll have done:** the whole assistant with your code, a log without personal data, and a runbook tested using only what’s written in it.
- **Time:** between 2 and 3 hours, not measured.

The assistant works while you’re watching it. On Monday the office will use it without you. Elsa, who’s taking charge, is going to find a complaint with no draft. That’s enough to see what the program is missing.

## One line per call

One line for every time the model was asked for a draft:

```text
{"momento": "2026-10-06 14:30", "mensaje": "M-17", "pedido": "P-320", "version": "v1", "resultado": "ok", "tokens_entrada": 335, "tokens_salida": 27}
```

`momento` is the time of the call. `ver.py` simulates the week and assumes the call is made when the message comes in; the assistant uses your computer’s clock.

Each line is one call. A complaint that was tried three times leaves three. To know how many were left without a draft, Elsa counts the distinct message numbers that have no `ok` line. If one catches her attention, she looks up M-17 in the messaging system, which already controls who gets in.

In that complaint, the customer wrote another phone number in the text: “Call me on 000-555-0199.” Saving the complete message would have copied a piece of personal data that wasn’t in any column.

There are two ways to build that line. A list of **forbidden** fields removes the name, phone and text, and lets through the address someone adds next month. A list of **allowed** fields leaves out whatever it doesn’t know. Error messages stay out too: they often carry the value that failed.

The order number still leads to a person if someone can look at the spreadsheet. The log needs limited access and a deletion date.

## After ten seconds, a person takes over

The program waits 10 seconds at most. That’s the **timeout**. If the model takes longer or there’s no connection, the screen shows the status and the time, with no draft, and the office writes.

```text
MODEL DOWN
  no answer       16
  What the office sees: P-303, delivered, 2026-10-05 10:05
```

The most useful part, joining the two systems, doesn’t depend on the model. Only those two failures are caught. A `KeyError` is a mistake of yours and, if you hide it behind “no answer”, nobody will fix it.

## Say what you divided by

```text
NORMAL WEEK
  ok              15
  no answer        1
  cost: 25.45 pesos; 1.59 per complaint; 0.42 per order
```

A **token** is the unit providers charge for text going in and out. Here the tokens and prices are made up. The calculation is the real one: you add up every call, including the ones for drafts nobody used. The one that didn’t answer counts as 0 because we don’t know how much it used, so 25.45 is a minimum.

The cost per order divides by the week’s 60 orders. It’s the one the owner can compare with what she makes on each. Always say what you divided by.

## A guide for when you’re not there

A **runbook** is a guide to resolving a known situation without calling whoever built the system. This one is for a different failure: the model works and what isn’t answering is the delivery app. The office’s screen says “We couldn’t check the notices” and has a “Reconnect” button, which our program doesn’t have.

1. **Recognize it.** The message appears on two complaints in a row.
2. **In the meantime.** Answer by calling the driver. Don’t use the last status left on screen.
3. **Check.** Open the delivery app from the office. If it won’t open, call its support line.
4. **If the app opens,** press “Reconnect” once and wait two minutes.
5. **Verify.** Find the most recent delivery in the app, later than the outage, and see that it shows here with the same time.
6. **If nothing changes,** tell Elsa, with the time and the order number.

Step 5 matters as much as step 4. The message going away doesn’t show that notices are coming in again.
