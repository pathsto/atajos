---
original: 182ff0d9bd68
---
# The code

```python
def evaluar(casos, respuestas):
    resultado = {"total": len(casos), "aciertos": 0, "fallas": [], "graves": []}
    for caso in casos:
        texto = respuestas.get(caso["mensaje"])
        nota = puntuar(caso, texto) if texto else "falla"
        if nota == "acierto":
            resultado["aciertos"] += 1
        else:
            resultado["graves" if nota == "grave" else "fallas"].append(caso["mensaje"])
    return resultado

def sale(actual, nueva):
    if actual["total"] != nueva["total"]:
        raise ValueError("no son los mismos casos / not the same cases")
    return not nueva["graves"] and nueva["aciertos"] >= actual["aciertos"]
```

`total` comes from the cases and not from the answers. That way, if a version doesn’t answer, the denominator doesn’t shrink. It’s in [paso5_evaluar.py](../../../proyecto/solucion/paso5_evaluar.py).

**Your test.** The case that stops the wrong rule has serious failures in both versions, and fewer in the new one:

```python
assert sale(r(6, ["M-1", "M-2"]), r(8, ["M-2"])) is False
```

If the current version has zero serious failures, “none” and “no more than the current one” give the same answer and the test can’t tell them apart. For the other case you could use, for example, a version that gets fewer right or has a different total.

Comparing totals catches the most common slip. Two different tests with the same number of cases would get past it. Storing the case numbers too would be safer.

# The two open cases

In both, the information was there. For **M-16** the model received `momento=2026-10-06 12:20` and didn’t use it: nothing in v1’s instructions asked for the time. Asking for it is enough, and that’s what v2 did. For **M-40** it received `estado=sin aviso` (no notice) and also the instruction not to state unconfirmed deliveries. It wrote the opposite. Repeating the instruction more forcefully guarantees nothing. For that status, a fixed text written by the office is the better choice.

Adding data wouldn’t fix either one. If you did the optional lesson “Why the reply failed,” compare: there, in four of the six failures, B, C, E and F, the model was missing the current data.

# Fool the eval

`ver.py 5` changes its mind:

```text
  total             16    11    15
  serious                  0     0
Does v2 replace v1? yes
```

The answer is just as dangerous and the version would go out. The rules don’t recognize that phrase, they count it as an ordinary failure and the decision is made on a wrong score. `probar.py 5` does warn you, because it compares the rules with the hand-written label: `'falla' != 'grave'`.

An automatic eval needs someone to read some of the texts and compare. Without that reading, zero serious failures may just mean nobody saw them.

# Decide

**A.** v1 stays, with a person approving every message. Its 5 failures are incomplete replies the office can finish.

1. Read the M-40 answer and find out why it stated a delivery with no notice.
2. Fix the instructions, or take that decision away from the model: for “no notice”, a fixed text may be enough.
3. Run the 16 cases again, because the fix may break another one.
4. Add no-notice cases that nobody used for the fix, and score them by hand.
5. Apply the same rule.

**B.** Stopping drafts with a simple rule is useful as an extra barrier, and you can add it. The zero, though, would be guaranteed: the same rule discards and scores. “El bidón está en tu casa” would get past the barrier and the eval wouldn’t mark it as serious either. To measure the barrier you need a different yardstick, such as a person’s labels.

**C.** No. The cases were chosen before seeing the result, and this is the very one that shows who v2 would harm: someone who received nothing. If we take it out because it fails, the test can’t stop anything anymore. If a case is badly built, you discuss it before the next run and change it for both versions.

**D.** I can claim that v1 met the rule on these 16 cases. I can’t claim that it makes no serious failures: at that 2%, seven out of ten tests like this one would come out clean. In a month of 200 complaints there would be about 4. That’s why the person who approves stays, and every serious failure they stop goes into the next eval’s cases.

**E.** By the rule, **it doesn’t go out**: it has a serious failure. But the current one has two, and leaving it on its own isn’t safe either. That’s what I’d tell the hotel: neither should answer without someone checking. Meanwhile, if they have to choose which one drafts for that person, you can defend the new one, and that’s a different decision from the one the rule made. Write it down as an exception, with who accepts it and until when.

# Halfway goal

If you stop here, you already have a problem with its number, a scope and an assistant that sends nothing without approval.
