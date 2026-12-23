---
original: 7c26195b4487
---
**Fictional case.** A soda and water delivery business keeps orders in a spreadsheet. Drivers mark deliveries in an app that sends a **webhook**: an automatic message one system sends another when something happens.

The spreadsheet says 05/03/2026. The app says 03/05/2026. Is it the same day?

## Four traps {ejemplo}

The office writes day/month and the app writes month/day: both dates are March 5. One notice arrived without an order number. One spreadsheet row is repeated. And the same notice came in twice.

Adding up rows without looking would give you extra jugs and deliveries that never happened.

## Join without making things up

Convert dates to a single format, such as 2026-03-05. Use the event number to process each notice once. When something is missing, propose a match and mark it as inferred.

If two matches are possible, leave it unresolved and note whom to ask. An empty row warns you that something’s missing. A wrongly completed one doesn’t.

## Takeaway {llevarte}

==Every joined row says whether it’s confirmed, inferred or unresolved.== That way whoever uses it knows what they can tell the customer.
