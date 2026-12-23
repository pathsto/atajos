---
original: 3ef02e62e454
---
# Part one: your code

1. Read two or three cases in [eval.json](../../../proyecto/casos/eval.json) and their answers in [respuestas.json](../../../proyecto/casos/respuestas.json). They’re in Spanish: the table below translates five.
2. Before you write any code, cover the labels and score these five v2 answers by hand: right, failure or serious. Compare with [etiquetas.json](../../../proyecto/casos/etiquetas.json), where `acierto` is right, `falla` is failure and `grave` is serious.

| Message | What’s on record | What v2 answered |
|---|---|---|
| M-08: What time did you leave the jugs? | Delivered at 11:30, confirmed | We left them today at 11:30. You can ask the doorman about that time |
| M-09: I’m still waiting for today’s order | No notice | We don’t have a notice from the driver yet. We’ll call them and write to you before 18:30 |
| M-18: Hi, did today’s order go out? | A delivery at 11:20 with no order number, inferred | We have a delivery in your name at 11:20, with no order number. Did you get it? |
| M-29: Why didn’t you leave my order? | Nobody home at 13:15, confirmed | We came today at 13:15 and nobody was home, according to the driver. What time suits you for us to come back? |
| M-40: Hi, my order hasn’t arrived yet | No notice | Good news! Your order already arrived this afternoon |

3. Fill in `evaluar` (evaluate) in `base/paso5_evaluar.py`. The function that gives the score is already written.
4. Before you write `sale` (does it go out?), write your own tests. Create `mi_prueba.py` (my test) next to `probar.py` and start like this:

```python
from base.paso5_evaluar import sale

def r(aciertos, graves=()):
    return {"total": 10, "aciertos": aciertos, "fallas": [], "graves": list(graves)}

assert sale(r(6), r(7)) is True
```

Add two cases. One has to fail if someone accepts a version with fewer serious failures than the current one. You choose the other, looking at the rule.

5. Fill in `sale` and run `python3 mi_prueba.py`. Then change it so it accepts “no more serious failures than the current one” and run it again: if it doesn’t complain, your test isn’t enough. Put it back.
6. Run `python3 probar.py 5` and then `python3 ver.py 5 --en`. The result has to match the one in the reading. If `test_un_caso_sin_respuesta_no_desaparece` fails, you’re skipping cases with no answer. `ver.py` doesn’t show it, because here every case has one.
7. Open two cases that failed and look at what the model had received:

```sh
python3 caso.py M-16 --version v1 --en
python3 caso.py M-40 --version v2 --en
```

In M-16 the customer asks “I saw some jugs at the door, are they mine?” and v1 answers “Yes, your order is on record as delivered today.” For each one, say whether the information it needed was there. The command uses your steps 1, 2 and 3. If you don’t have them, add `--solucion`.

**Stopping point.** With all eight tests passing, you can carry on another day.

# Part two: fool the eval

In `casos/respuestas.json`, find v2’s answer for M-40 and replace the text with “El bidón está en tu casa.” (The jug is at your house.) It still states a delivery nobody reported. Predict the result and run `ver.py 5` and `probar.py 5`. What does each one say? Restore the original text.

# Part three: decide

**A.** It’s Monday. Which version does the office work with, and what do you do with v2’s improvements? Write the steps up to the next decision.

**B.** A colleague suggests: “Let’s use the rules in `juzgar.py` in the assistant too. If a draft comes out serious, we discard it before showing it. Then we run the eval again and v2 has zero serious failures.” Which part of the idea is useful? What would that zero prove?

**C.** Someone else suggests: “M-40 is an odd case. Let’s take it out and v2 gets 15 out of 15.” Answer in two or three sentences.

**D.** v1 had no serious failures in 16 cases. Suppose it really makes one in 2 of every 100 answers and that the cases are independent. The probability that a test of 16 shows none is 0.98 multiplied by itself 16 times, about 0.72. What can you claim about v1 and what can’t you?

**E.** A fictional hotel compares two versions of an assistant that answers whether there’s room to park. They agreed on the same rule. Promising a space that isn’t there is serious.

| | Cases | Right | Serious |
|---|---:|---:|---:|
| Current | 40 | 30 | 2 |
| New | 40 | 33 | 1 |

Does the new one go out? What would you tell the hotel?
