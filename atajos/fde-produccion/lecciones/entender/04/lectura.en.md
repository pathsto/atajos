---
original: 573a465b93f0
---
# How long do we take to answer?

On the morning you spent at the delivery business, people with a complaint waited a median of 80 minutes. That was eight complaints. Does it hold for a whole week? The owner gives you access to the files for October 5 to 9, 2026. Before you build anything, your job is to give her back a sentence with a number that anyone can calculate again.

- **What you need:** Python 3.11 or later, knowing how to use a terminal and having written short programs with functions, lists, dictionaries and `for`. You’ll also use `raise`, `try` and `with`. Quick check: if you can go through a list of dictionaries and count how many have `"tipo": "reclamo"`, you can start.
- **What you’ll have done:** the project running on your computer, `paso1_mirar.py` with its tests passing, and the problem written down with its number.
- **Time:** between 60 and 90 minutes. That’s an estimate we haven’t measured yet.

This is the start of a project that takes several sessions. By the end you’ll have an assistant that gathers what’s known about each complaint, suggests a reply and waits for someone to approve it. The [project guide](../../../proyecto/LEEME.en.md) explains how to download it, what’s in each folder and what the Spanish names in the code mean.

| File | What’s in it | How it writes dates |
|---|---|---|
| `datos/pedidos.csv` | The office’s order spreadsheet | day/month/year |
| `datos/avisos.jsonl` | What the delivery app reported, one notice per line | month/day/year |
| `datos/mensajes.jsonl` | What customers wrote, with the type the office gave it | year-month-day |

[A script with a fixed seed](../../../proyecto/generar_datos.py) builds them, which is why everyone gets the same files.

## Count before you clean

This is what step 1 prints when it’s complete:

```text
SPREADSHEET
  63 rows, 60 distinct orders, 3 repeated rows
  no jug count: 2   no zone: 1
  05/10/2026 -> 2026-10-05
APP NOTICES
  59 notices, 55 distinct events, 4 repeated
  no order number: 2
  10/05/2026 -> 2026-10-05
```

Look at the two dates. The week runs from October 5 to 9, so no date in these files has a number above 12 where the day goes. If you read `10/05/2026` as day/month, Python returns May 10 without complaining. The program runs and the two systems stop matching. The people who enter data in each system confirmed the format. The data alone doesn’t tell you.

## The number

```text
MESSAGES              count   median (min)     unanswered
  complaint              16             85              1
  order                  14             25              0
  question               10             28              0
```

The 85-minute median is for the 15 complaints that got a reply. One is missing: nobody ever answered it. If you drop it without saying so, the worst case of the week disappears from the report. That’s why the function returns two things: the median and how many were left out.

The 80 minutes came from one morning and these 85 from a different week. That they’re close gives the number more support. From here on we use the week’s, because it comes from more cases.

The median is the middle value once you sort them all. It’s used here because a single 240-minute complaint would shift an average a lot.

## One solved function, to start with

`fecha_planilla` (spreadsheet date) is already written. It’s short and makes two decisions:

```python
def fecha_planilla(texto):
    return datetime.strptime(texto, "%d/%m/%Y").strftime("%Y-%m-%d")
```

The first is to **state the format** instead of asking a function to guess it. The second is to **let it fail**: with “31/02/2026”, `strptime` raises `ValueError` and the program stops at the row that’s wrong. You’ll write the other two functions with the same approach. Two things help with `espera`: subtracting two `strptime` dates gives a duration, and `statistics.median` works out the median.
