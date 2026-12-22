---
original: d96d9fd93794
---
**Fictional case.** You’re handing over the on-call shift. The ticket office wants its confirmation screen available 99.9% of the time over a 30-day month. There had been no outages until today. The team agreed to pause routine changes if it uses up its budget.

Write a short handover note. You’ll need a calculation, an explanation and a test.

## What the logs show {ejemplo}

The team released a configuration file with a required field missing. Every copy of the confirmation screen loaded the file without checking it and stopped responding. The on-call team restored the previous version. The total outage lasted 30 minutes.

During the outage a customer lost the reply to a payment request. The ticket office recorded the parameters and idempotency key it sent to Stripe. The outcome is still unknown.

## Write the note

Calculate the downtime allowance at the start of the month and subtract the incident. Decide whether the pause rule kicked in and whether that alone is enough to recommend another release.

Underline what changed and circle what allowed all the copies to fail together. Separate the recovery step from the improvement still needed.

## Test your proposal

On paper, design an isolated test with simulated payments. Say what a customer should still see if the field is missing and how you would recognise another attempt at the same operation. Write down when you’d stop the test.

## Takeaway {llevarte}

==Leave a note the next person on call can verify.== Someone else should be able to repeat your test and tell whether the change worked.
