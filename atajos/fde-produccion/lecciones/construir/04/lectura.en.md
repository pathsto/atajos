---
original: e5a1f202092d
---
# The draft doesn’t send itself

- **What you need:** steps 1, 2 and 3 complete, and having used `INSERT`, `SELECT` and `UPDATE` in SQL before.
- **What you’ll have done:** `paso4_aprobar.py` with its tests passing, and four complaints handled by you.
- **Time:** between 60 and 90 minutes, not measured.

A customer wrote: “Nothing arrived.” The office opens the assistant and sees this:

```text
M-17 · P-320 · nobody home, confirmed · 2026-10-06 10:40
  El repartidor pasó hoy a las 10:40 y anotó que no había nadie. ¿Cuándo te queda bien que vuelva?
```

The draft says: “The driver came today at 10:40 and recorded that nobody was home. When would it suit you for them to come back?” The first line comes from your previous three steps. The model wrote the second. Between that text and the customer there has to be a person who reads it.

## There’s no model here

The project uses a **fake model**: an object with the same shape as a model that returns answers written in advance. Whoever built the project wrote them, with mistakes on purpose. It lets you build and test everything around the model, for free and with the same result every time. It can’t tell you whether a real model writes well.

The code that calls it builds a prompt with the order’s situation and the customer’s message. You can see it in [asistente.py](../../../proyecto/comun/asistente.py). The fake model ignores it. A real one would read it.

## What gets approved

You approve a text, not a complaint or a shift. If someone adds a sentence after the sign-off, nobody has read that sentence. The earlier approval is dropped and a new one is needed.

```text
  send -> STOPPED: nobody approved it
  Olga approves
  someone adds a sentence
  send -> STOPPED: nobody approved it
  Olga approves the new text
  send -> it went out
  send -> already sent
  messages in enviados (sent): 1
```

## Where the stop lives

You could tell the model “don’t send anything without approval”. That would be a request, and a model may not follow it. Here the model only returns text: it has no function for sending. The only thing that sends is `enviar`, and it checks the sign-off in the database before writing.

A sign-off doesn’t prove anyone read the text. If the office approves 200 in a row without looking, the stop is there and does nothing. It helps to show the status and the backing next to the text, so they can be compared at a glance.
