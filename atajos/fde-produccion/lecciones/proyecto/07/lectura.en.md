---
original: 37a40fa3b000
---
# One page and five minutes

Tomorrow you’re showing the assistant to someone who doesn’t program. They won’t read your six files. They’ll read one page and, with luck, give you five minutes.

- **What you need:** all six steps complete. If you’re missing one, use the output saved in `salidas/`.
- **What you’ll have done:** a one-page README and a five-minute demo rehearsed against the clock.
- **Time:** between 90 minutes and 2 hours, not measured.

## The page

The README answers four questions, in this order.

| Question | What goes there | What spoils it |
|---|---|---|
| What was the problem? | Who had it and the number you measured | Starting with the tools |
| What changed? | What you checked, with the command to repeat it | A number nobody measured |
| What went wrong? | What didn’t work and what you did | “Everything worked” |
| What would you do next? | The next thing and why it comes first | A wish list |

It also says how to run it and what’s fictional. Saying so up front takes nothing away from it. What makes people distrust you is finding out on their own.

The easiest number to make up without meaning to is the improvement. You measured how long people waited before. You didn’t measure how long they wait with the assistant, because nobody has used it. What you can claim is how many complaints had their answer in the systems.

## The five minutes

1. **The problem.** The sentence with its number.
2. **An easy case.** Open `oficina.py` and approve a confirmed one.
3. **A hard case.** M-21, the customer with two orders. Show that the system doesn’t pick one.
4. **What went wrong.** v2 got more right and didn’t go out. Read its answer to M-40.
5. **What you’d do next,** and a question for whoever is listening.

Rehearse with a clock and run `--reiniciar` before you start. If something doesn’t work on the day, `salidas/` has what each step prints.
