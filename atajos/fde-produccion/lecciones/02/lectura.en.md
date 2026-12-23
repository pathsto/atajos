---
original: f41ef9a62919
---
# Forty messages in one morning

The owner of the fictional delivery business wants a bot to answer WhatsApp. She says they’re slow to reply and customers leave because of it. You start with **discovery**, the stage for understanding the problem before building. You spend a morning next to the person who answers and write down every message.

| Type of message | Count | Minutes of work per message |
|---|---:|---:|
| Placing an order | 22 | 1 |
| Asking about prices or hours | 10 | 1 |
| Complaining about a missing delivery | 8 | 9 |

Before you go on, choose which row you’d tackle first.

## The biggest row is misleading

Orders make up more than half of the messages and add up to 22 minutes. Questions add up to 10. Complaints take 8 × 9 = 72 minutes. Out of a total of 104, that’s 69%.

A bot that answered prices and hours perfectly would save at most 10 minutes that morning. It could shine in a demo and change nothing for someone waiting for their water.

## What you saw and what you were told

To answer a complaint, the office looks up the order in its spreadsheet, looks up the delivery in the drivers’ app and, if they disagree, makes a phone call. You also measure how long each person waited for an answer about their delivery, in minutes:

35, 50, 60, 70, 90, 120, 150, 240

With eight values, the median is the average of the middle two: (70 + 90) ÷ 2 = **80 minutes**. Half of them waited that long or longer.

Now sort the statements by what backs them up:

- **You saw it:** every complaint means checking two systems.
- **You measured it:** an 80-minute median, across eight complaints on a single morning.
- **You were told:** customers leave because of the delay. Nobody has checked how many left or why.

## The sentence you take away

> People complaining about a delivery wait a median of 80 minutes because the office checks two systems by hand and calls the driver. We measured one morning. We still don’t know whether that wait costs customers.

The sentence names no tool. It leaves several ways out, including one with no AI: showing both sets of records side by side. The UK government’s service manual suggests the same when a team is handed a ready-made solution: question it and reframe it as a problem.

Five questions work on almost any visit. Who does this today? Can you show me the last case? How long did it take? What happened when it went wrong? Who has to agree before it changes?
