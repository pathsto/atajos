---
original: 0ac39d906e15
---
# Part one: your code

1. Before you open the tests, list the fields you’d keep and note what Elsa uses each one for. If you can’t find a use, drop it. Compare with the line in the reading, then fill in `linea_de_registro` (log line), `pedir_borrador` (ask for a draft) and `costo` (cost) in `base/paso6_operar.py`.
2. Run `python3 probar.py 6` and then `python3 ver.py 6 --en`.
3. Run `python3 probar.py`. With all six steps complete it has to end in `OK`.

**Stopping point.** With all the tests passing, you can carry on another day.

# Part two: the whole assistant

4. Start over and use your complete version, without `--solucion`:

```sh
python3 oficina.py --reiniciar --en
python3 oficina.py --persona "Your name" --en
python3 oficina.py --persona "Your name" --modelo-caido --en
```

In the second run, handle three complaints and quit with `q`. In the third, the first one still shows the draft that was saved: skip it with `s`. The next ones don’t have one: answer one by hand. The first is M-16, delivered at 12:20: “I saw some jugs at the door, are they mine?”

5. Open `mi-salida/registro.jsonl` and look for names, phone numbers or customers’ words. There shouldn’t be any.

6. Run it again with `--modelo-caido`, skip two complaints and quit. How many `sin respuesta` (no answer) lines are there now, and how many different complaints?

# Part three: break it on purpose

In `casos/respuestas.json`, change v1’s `"M-17"` key to `"M-99"` and run `ver.py 6`. Then, in `pedir_borrador`, catch `Exception` instead of the two failures and run it again. Which of the two versions would you rather have in production? Restore both files.

**Stopping point.** For what comes next it helps to have another person for a while. You can also do it with an AI assistant or on your own: see how below.

# Part four: no steps

**A.** Write a runbook of up to seven steps for “the assistant isn’t showing drafts”. Someone in the office who can’t program will follow it. Elsa is responsible for the system. Give it to someone who doesn’t know the project, run `oficina.py` with `--modelo-caido` and watch without helping. Fix the text wherever they get stuck.

If there’s nobody, choose one of these two ways. Give only the runbook to an AI assistant and ask it to say what it would do at each step and where it would hesitate, without filling in what’s missing. Or wait a day and follow it yourself to the letter, without using anything you remember.

**The next two are optional,** about 10 more minutes.

**B.** A fictional provider also charges for attempts that get cut off. Each call costs 1.70 pesos. In a month, 200 complaints come in and 1 in 5 needs a second call. How much does the month cost? And each complaint?

**C.** Someone wants to add the customer’s name to the log “to search faster”. What do you answer?
