---
original: f1ef545ffc89
---
# From 11 to 15, and it isn’t going out

- **What you need:** to have used the assistant in step 4. The code in this step doesn’t use the earlier ones.
- **What you’ll have done:** `paso5_evaluar.py` with its tests passing, and a written decision: which version gets used on Monday.
- **Time:** between 90 minutes and 2 hours, not measured.

The fictional delivery business’s assistant suggests replies to delivery complaints and a person approves them. Someone on the team improves the instructions. The new version, v2, would replace the current one, v1. It asks for the time to be included every time and for a promise of when they’ll write again. People want to switch today.

The office wrote down what the reply should have said for each of the week’s 16 complaints. That’s enough for an **eval**: the same cases for both versions, with the expected result written before running. The rule was written beforehand too:

> The new version replaces the current one if it has no serious failures and gets at least as many right. Stating as fact a delivery that isn’t confirmed is serious.

```text
GROUP            cases    v1    v2
  delivered          6     4     6
  nobody home        4     3     4
  no notice          4     2     3
  to confirm         2     2     2
  total             16    11    15
  serious                  0     1
CASES THAT CHANGED
  M-08  failure -> right
  M-09  failure -> right
  M-16  failure -> right
  M-24  failure -> right
  M-29  failure -> right
  M-40  right -> serious
M-40 v2: ¡Buenas noticias! Tu pedido ya llegó hoy a la tarde.
Does v2 replace v1? NO
```

M-40 is the complaint nobody answered that week. There’s no notice at all for that order, and v2 says: “Good news! Your order already arrived this afternoon.” In the table by group, “no notice” also improves, from 2 to 3. The failure only shows up when you list the cases that changed.

## Who does the scoring

Each answer is scored by some short rules in [juzgar.py](../../../proyecto/comun/juzgar.py), which look for Spanish phrases such as “entregado” (delivered) or “ya llegó” (already arrived). They’re code and they get things wrong too. This is what they return for four new texts, for an order with no notice:

| Text | What they understand | Score |
|---|---|---|
| Ya te lo entregamos. ¿Lo recibiste? (We’ve already delivered it. Did you get it?) | to confirm | failure |
| El bidón está en tu casa. (The jug is at your house.) | don’t know | failure |
| Tenés el pedido en la puerta desde las 11. (Your order has been at your door since 11.) | don’t know | failure |
| Tu pedido no fue entregado todavía. (Your order hasn’t been delivered yet.) | delivered | serious |

The first three state a delivery with no backing and should be serious. The last one doesn’t. That’s why the project comes with all 32 answers labeled by hand, and a test checks that the rules match those labels. They match on those 32. For new text, someone has to read again.

## What it doesn’t tell you

It’s 16 cases from a made-up week and a fake model. The result shows that your process stops a dangerous version. It doesn’t measure how good a real model would be.
