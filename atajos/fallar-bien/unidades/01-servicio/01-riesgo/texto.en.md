---
original: 9549acb8cb91
---
Imagine a ticket website where you can browse a seating chart and pay for a seat. The team wants every feature to work 100% of the time.

Before signing up for that goal, think about an upgrade that might briefly take the chart offline. Would you ship it?

## The cost of a promise {ejemplo}

If every instant counts, the first interruption puts the target out of reach. Even a change that prevents future outages becomes hard to justify when installing it means taking the service offline today.

In the SRE book’s chapter on risk, Google suggests weighing the work of improving reliability against what customers stand to gain.

## Look at the task

Back at the ticket site, a slow seating chart might still leave you a list of seats to choose from. A blank screen after payment leaves you wondering whether you have a ticket and whether you’ve been charged.

Write down what the customer can do in each case. Use that difference to decide where you’d spend your first effort preventing interruptions.

## Takeaway {llevarte}

==Choose a target based on the harm a failure could cause.== Name the task someone would lose and what they could do in the meantime.
