---
original: 9d1c94c46b01
---
# Someone else can run it and argue with it

You hand the folder to someone and write: “Run the office.” They copy what they see in the folder and get this:

```text
$ python3 oficina.py --en
Missing --persona: someone has to sign off on every message.
```

The program did the right thing. Your instructions were missing something that was obvious to you. In this lesson you hand it to someone who only has what’s written down.

- **What you need:** all six steps complete and, if you can, another person for an hour. You can also do it on your own: the practice says how in each part.
- **What you’ll have done:** instructions that could be followed without help, a log of three decisions and a demonstration that starts with a case that gets stopped.
- **Time:** between 2 and 3 hours, not measured.

## Watch without helping

The other person reads out loud what they’re about to do. You don’t touch the keyboard or answer questions. Write down every time they hesitate:

| Where they got stuck | What the text said | What I changed |
|---|---|---|
| Opening the office | “Run the office” | The whole command, with `--persona "Your name"` |

The fix goes in the instructions, not in the conversation. Then you start again from a clean folder, because the old one already has files created and steps done.

## Decisions people can argue with

Whoever receives the project will ask why you didn’t do it another way. A decision log answers three things: what you chose, what you ruled out and with which test.

| Decision | Option ruled out | Test that ruled it out |
|---|---|---|
| A notice that could belong to two orders stays unresolved | Assigning it to the first one in the spreadsheet | With that option, `ver.py 2` shows P-333 as delivered and no notice says so. `test_dos_pedidos_posibles_no_se_elige` fails |

A test rules out an option only if that option **gives a different result**. If both give the same one, it’s no use for choosing, even if it passes.

## Start with what gets stopped

A message that goes out fine looks like any program that sends messages. What you built shows when something doesn’t go out. These three cases end up stopped:

- `python3 ver.py 4 --en`: a draft nobody signed off.
- `python3 ver.py 5 --en`: a version that gets more right and doesn’t replace the current one.
- `python3 caso.py M-21 --version v1 --en`: a customer with two orders and only one delivery.

Before you run the one you pick, explain the situation and ask: “What should the program do?” Run it and compare. Only then show one that goes out, so the difference is visible. At the end, let the other person choose which case to try.
