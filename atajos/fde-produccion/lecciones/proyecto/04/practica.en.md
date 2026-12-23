---
original: d66c52451867
---
# Part one: your code

1. Fill in `aprobar` (approve), `editar` (edit) and `enviar` (send) in `base/paso4_aprobar.py`.
2. Run `python3 probar.py 4` and then `python3 ver.py 4 --en`. If only `test_lo_guardado_sigue_al_volver_a_abrir` fails, the change isn’t being committed to the database: the sent message would vanish when the program closes.

**Stopping point.** With all six tests passing, you can carry on another day.

# Part two: play the office

3. The whole assistant also needs step 6, which you haven’t written yet. For now, run it with the solution:

```sh
python3 oficina.py --persona "Your name" --solucion --en
```

4. Handle the first four complaints. For each one, compare the draft with the status before you approve. Two of the four are incomplete: write the missing text yourself, in Spanish or in English. The table below translates what each customer wrote and what each draft says.
5. Quit with `q` and run it again. The ones you already sent shouldn’t appear.

| Message | The customer | The draft |
|---|---|---|
| M-02 | Hi, did you come today? I was out all morning | The driver recorded delivering your order today at 10:05 |
| M-03 | I was home and nobody rang the bell. What happened to my order? | The driver came today at 09:50 and recorded that nobody was home. When would it suit you for them to come back? |
| M-08 | What time did you leave the jugs? The doorman can’t tell me | Your order is recorded as delivered today |
| M-09 | I’m still waiting for today’s order | We don’t have a notice from the driver about your order yet. We’re checking |

If you want to start over, run `python3 oficina.py --reiniciar --en`.

# Part three: break it on purpose

Remove what drops the approval from `editar` and run `ver.py 4`. What text did the customer receive, and who is recorded as approving it? Put it back.

# Part four: decide

**A.** Complaint M-18 has the backing “inferred”. Someone replaces the draft with: “Your order was delivered at 11:20.” Would you approve it? Write your version.

**B.** It’s 16:30. Olga approves “We don’t have a notice from the driver about your order yet”, but the message waits in a queue. At 16:40 the delivery notice comes in. At 16:45 the message goes out. Nobody changed the text. What went wrong? Suggest a check.
