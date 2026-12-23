---
original: 9272c301547b
---
# Part one: get it running

1. Download the project and go into the `proyecto` folder, as the [guide](../../../proyecto/LEEME.en.md) explains.
2. Run `python3 probar.py --solucion`. It has to end in `OK`. If it doesn’t, sort that out before going on: the problem is in the setup and not in your code.

**Stopping point.** If you got this far, the setup is done and you can carry on another day.

# Part two: your code

3. Open the three files in `datos/` and look at the first ten rows of each.
4. In `base/paso1_mirar.py`, read `fecha_planilla`, which is already solved, and fill in `fecha_app` (app date) and `espera` (wait).
5. Run `python3 probar.py 1` until all five tests pass, and then `python3 ver.py 1 --en`.

If a test fails, read its name and open [test_paso1.py](../../../proyecto/pruebas/test_paso1.py): the example that didn’t work is there.

# Part three: break it on purpose

In `fecha_app`, change the format so it reads day/month. Before you run anything, write down what you expect to happen. Then run `ver.py 1` and the tests. Which of the two warned you? Put it back and check that the tests pass again.

# Part four: decide

**A.** Someone suggests detecting the format automatically: “If the first number is greater than 12, it’s the day. If not, it’s the month.” What happens with this week’s spreadsheet?

**B.** A fictional bicycle repair shop measured how long it takes to answer quote requests, in minutes: 10, 20, 30 and 40. Two other requests are still unanswered and have already been waiting for more than 40 minutes. The shop reports: “Our median is 25 minutes.” Write the full report. What’s the median if you count all six? Can you know it?

**C.** Rewrite the problem sentence from your morning in the office with what these files show. Say which part comes from the week’s data, which part you saw only that morning, and one thing you don’t know yet.
