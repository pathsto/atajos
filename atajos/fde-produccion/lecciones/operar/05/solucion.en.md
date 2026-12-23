---
original: 1dac7eb134d3
---
# The three tests that prove nothing

**Number 2.** Saving in two transactions also leaves everything the same on the second run: if nothing is interrupted, both options give the same result. *What would work* is interrupting the program between one write and the other. That’s what `test_un_corte_en_el_medio_no_pierde_la_visita` does: with two transactions, the visit is lost.

**Number 3.** That result favors the option they ruled out. *What would work* is showing M-40: v2 says an order arrived when there’s no notice at all, and the rule, written beforehand, allows no serious failures.

**Number 4.** A forbidden list that removes name, phone and text doesn’t leave any names or phone numbers today either. The difference shows when someone adds a field. *What would work* is giving `linea_de_registro` a field nobody expected, as `test_un_campo_que_nadie_previo_no_pasa` does.

Number 1 works because, if the sign-off were kept, the message would go out with the added sentence. Number 5 compares both options and shows where the result changes.

# One possible set of instructions

> **What it is.** A practice program for the office of a fictional soda and water delivery business. The customers, orders and replies are made up. It doesn’t send anything: it writes to a database.
>
> **Before you start.** You need Python 3.11 or later. In the terminal, `python3 --version` has to show 3.11 or a higher number.
>
> **1.** Open the terminal in this folder, the one with `oficina.py`.
>
> **2.** Run `python3 probar.py`. The last line says `OK`.
>
> **3.** Run `python3 oficina.py --persona "Your name" --en`. Complaint M-02 appears with its status and a draft.
>
> **4.** Compare the time in the draft with the one in the status. If they match, type `a` and press Enter. It says “Sent. Approved by” and your name.
>
> **5.** Type `q` and press Enter to quit. It says “Sent in total: 1”.
>
> **To start over:** `python3 oficina.py --reiniciar --en`.

Common snags: the terminal is open in another folder; `--persona` is missing; `probar.py` says there are tests waiting for code, because the `base/` that was copied isn’t filled in; or the office doesn’t show M-02, because it had already been sent in that copy.

# One possible decision

| Decision | Option ruled out | Test that ruled it out |
|---|---|---|
| A case with no answer counts as a failure | Skipping it | With three cases and only one answer, `evaluar` gives 1 of 3. Skipping gives 1 of 1. `ver.py 5` was no use: there, every case has an answer |

Yours can be different. Check whether someone could defend the option you ruled out. “It works” against “it doesn’t work” isn’t a decision.

# One possible demonstration

“Olga hasn’t signed off this draft yet and someone presses send. What should happen?” You run `ver.py 4 --en` and read the first `STOPPED` line together. Then you go on to “it went out”, with the sign-off in place.

If they ask “can we turn it on this Monday?”, one possible answer is: “To see the status next to each complaint, we can start with one area. We wrote the replies ourselves: I haven’t tested it with a real model. We’d need to run the eval with that model and have one of you take charge.”
