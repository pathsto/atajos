---
original: 93b55169bd04
---
# Part one: your code

1. Read two or three cases in [eval.json](../../../proyecto/casos/eval.json) and their answers in [respuestas.json](../../../proyecto/casos/respuestas.json). They’re in Spanish: if you don’t read it, follow the scores in the output.
2. Before you write any code, cover the labels and score five of v2’s answers by hand: right, failure or serious. Compare with [etiquetas.json](../../../proyecto/casos/etiquetas.json).
3. Fill in `evaluar` (evaluate) and `sale` (does it go out?) in `base/paso5_evaluar.py`. The function that gives the score is already written.
4. Run `python3 probar.py 5` and then `python3 ver.py 5 --en`. The result has to match the one in the reading. If your total is 15 instead of 16, check what you do with a case that has no answer.
5. Open two cases that failed and look at what the model had received:

```sh
python3 caso.py M-16 --version v1 --en
python3 caso.py M-40 --version v2 --en
```

For each one, say whether the information it needed was there. The command uses your steps 1, 2 and 3. If you don’t have them, add `--solucion`.

**Stopping point.** With all seven tests passing, you can carry on another day.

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
