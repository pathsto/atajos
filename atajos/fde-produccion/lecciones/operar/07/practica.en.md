---
original: fa27aadd6525
---
Every afternoon, a fictional moving company decides which truck to send the next day: small, medium or large. Teo decides, looking at the form the customer fills in. You built a program that suggests the size. Nadia, the owner, signed this sheet before you started:

- **Never:** suggest a truck smaller than the one needed. The move gets cut off halfway.
- **Right answers:** at least 5 out of every 6. No answer counts as a failure.
- **Cases:** 24 moves in a row, with at least 4 offices.
- **Who decides:** Nadia.
- **Way back:** if a move goes out with too small a truck because someone followed the program, Teo goes back to deciding alone that same day.

You ran the program in shadow mode. The driver wrote down “Needed” at the end of each move.

| No. | Type | Program | Teo | Needed |
|---|---|---|---|---|
| 1 | apartment | small | small | small |
| 2 | house | medium | medium | medium |
| 3 | apartment | medium | small | small |
| 4 | house | large | large | large |
| 5 | apartment | small | small | small |
| 6 | office | medium | medium | medium |
| 7 | house | medium | large | medium |
| 8 | apartment | small | small | small |
| 9 | apartment | no answer | medium | medium |
| 10 | house | medium | medium | medium |
| 11 | apartment | small | small | medium |
| 12 | apartment | medium | medium | medium |
| 13 | house | large | large | large |
| 14 | office | large | large | large |
| 15 | apartment | small | small | small |
| 16 | house | medium | medium | medium |
| 17 | house | large | medium | large |
| 18 | apartment | small | small | small |
| 19 | house | large | medium | medium |
| 20 | apartment | medium | medium | medium |
| 21 | office | medium | medium | medium |
| 22 | house | medium | medium | medium |
| 23 | apartment | small | medium | small |
| 24 | house | large | large | large |

Your notes from the test:

- The program ran the afternoon before each move, except for number 17. That day the connection failed and you ran it the next morning, when the customer had already added a wardrobe and a refrigerator to the form.
- In number 11 there was a piano. The form doesn’t ask about pianos.

# Part one: count

1. How many did the program get right? And Teo?
2. How many times did each of them suggest a truck smaller than the one needed? And larger?
3. On how many do they agree? In how many of those were both wrong?

# Part two: what counts

4. What do you do with move 17? Redo the count of right answers.
5. Compare the test with the sheet, line by line.

**Stopping point.** Keep your numbers. The second half uses them.

# Part three: decide

6. Write to Nadia in five lines: whether it goes ahead, why, what changes and how the test continues.
7. Teo says: “I got number 11 wrong just like the program did, so it isn’t the program’s fault.” What do you answer?

# Part four: the second round

The form now asks about pianos and other large objects. You ran 48 new moves, all of them the afternoon before, and 8 were offices. The program got 42 right. It suggested a larger truck in 4 and gave no answer in 2. It never suggested a smaller one.

8. With the same sheet, where the 24 cases were the minimum, does it go ahead? To which step?
9. If the serious error happened in one of every 20 moves, what was the probability of not seeing it in 48? Which part of the sheet covers that risk?

# Part five: three errors

This summary is about the first round. Three sentences are wrong. Find them and correct them.

1. The program got 20 out of 24 right, which is 5 out of every 6. It meets the sheet and can go ahead.
2. It’s enough to check the moves where the program and Teo differ, because they agree on the others.
3. The move with no answer counts as a failure, because the sheet says so.
4. Suggesting a larger truck costs money, but the sheet doesn’t rule it out.
5. Three offices don’t meet the minimum number of cases the sheet asks for.
6. If Teo had had to confirm every suggestion, he would have stopped the one for move 11.
