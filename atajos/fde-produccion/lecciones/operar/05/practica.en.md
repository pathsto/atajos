---
original: 67232f65960d
---
# A log with three tests that prove nothing

Someone finished the project and wrote down five decisions. All of them are good and all the tests were really run. In **three**, the test doesn’t rule out the other option. Find them and write which test would work.

| | Decision | Option ruled out | Test they wrote down |
|---|---|---|---|
| 1 | Editing a draft removes its sign-off | Keeping it even if the text changes | In `ver.py 4`, after a sentence is added, sending gets stopped |
| 2 | The event and the visit are saved in a single transaction | Saving them in two | I ran `ver.py 3`: the second run leaves everything the same |
| 3 | The office stays with v1 | Switching to v2 | In `ver.py 5`, v1 gets 11 of 16 right and v2, 15 |
| 4 | The log has a list of allowed fields | A list of forbidden fields | I searched `registro.jsonl` for names and phone numbers and there weren’t any |
| 5 | Of two notices about the same order, the most recent one counts | The last one in the list | I ran `ver.py 2` with both. With the other one, “delivered” drops from 46 to 45: P-341 shows as nobody home even though it was delivered at 15:30 |

**Stopping point.** With all three corrected, you can carry on another day.

# Hand it over

1. Copy the `proyecto` folder somewhere else and delete `mi-salida/` from the copy, if it’s there.
2. In the copy, write `ENTREGA.md` (handover): what has to be installed, which commands to run and in what order, what should appear after each one, and what’s made up. It should end with one complaint handled in the office, using your code.
3. Give it to someone and watch without helping. If you’re on your own, wait a day, make another copy and follow the text to the letter, without using anything you remember.
4. Fill in the table of snags from the reading and fix `ENTREGA.md`.
5. Repeat from another clean folder. You’re done when they reach the end without asking you anything.

# Your three decisions

Write `DECISIONES.md` (decisions) with three of your own: what you chose, what you ruled out and which test ruled it out. Run each test with both options. If the result is the same, find another one. Don’t use the ones in the log above.

# Your demonstration

Pick one case that gets stopped and one that goes out. Show them in that order to the person who followed the instructions, and ask them to say first what they expect. Then have them choose a case and suggest a decision different from one of yours. Answer with a test. If you don’t have one, say “I didn’t test that” and write down which one it would take.

If you’re on your own, write down what should happen before you run each case. Then give your `DECISIONES.md` to an AI assistant and ask it to suggest a decision different from one of yours, or write the best defense you can of an option you ruled out. Answer the same way, with a test.

# How it’s checked

- Someone, or you on another day, got from the clean folder to a handled complaint using only `ENTREGA.md`.
- Every snag in the table has a change in the text.
- The options ruled out are reasonable: someone else could defend them.
- Every test gives one result with what you chose and another with what you ruled out.
- The demonstration starts with the case that gets stopped, and what was expected was said or written down before seeing it.
