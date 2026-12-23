---
original: 42f42f850142
---
# Friday afternoon, no model

- **What you need:** steps 1 to 4 complete.
- **What you’ll have done:** the whole assistant with your code, a log without personal data, and a runbook another person was able to follow.
- **Time:** between 2 and 3 hours, not measured.

The assistant works while you’re watching it. On Monday the office will use it without you. Elsa, who’s taking charge, has three questions: what she’ll be able to see afterward, what she does if the model goes down and how much she’ll pay.

## What she’ll be able to see

One line for every time the model was asked for a draft:

```text
{"momento": "2026-10-06 14:30", "mensaje": "M-17", "pedido": "P-320", "version": "v1", "resultado": "ok", "tokens_entrada": 335, "tokens_salida": 27}
```

By counting lines, Elsa knows how many complaints were left without a draft and whether it happens more with one version than another. If one catches her attention, she looks up M-17 in the messaging system, which already controls who gets in.

In that complaint, the customer wrote another phone number in the text: “Call me on 000-555-0199.” Saving the complete message would have copied a piece of personal data that wasn’t in any column.

There are two ways to build that line. A list of **forbidden** fields removes the name, phone and text, and lets through the address someone adds next month. A list of **allowed** fields leaves out whatever it doesn’t know. Error messages stay out too: they often carry the value that failed.

The order number still leads to a person if someone can look at the spreadsheet. The log needs limited access and a deletion date.

## What she does if it goes down

The program waits 10 seconds at most. That’s the **timeout**. If the model takes longer or there’s no connection, the screen shows the status and the time, with no draft, and the office writes.

```text
MODEL DOWN
  no answer       16
  What the office sees: P-303, delivered, 2026-10-05 10:05
```

The most useful part, joining the two systems, doesn’t depend on the model. Only those two failures are caught. A `KeyError` is a mistake of yours and, if you hide it behind “no answer”, nobody will fix it.

## How much she’ll pay

```text
NORMAL WEEK
  ok              15
  no answer        1
  cost: 25.45 pesos; 1.59 per complaint; 0.42 per order
```

A **token** is the unit providers charge for text going in and out. Here the tokens and prices are made up. The calculation is the real one: you add up every call, including the ones for drafts nobody used. The one that didn’t answer counts as 0 because we don’t know how much it used, so 25.45 is a minimum.

The cost per order divides by the week’s 60 orders. It’s the one the owner can compare with what she makes on each. Always say what you divided by.
