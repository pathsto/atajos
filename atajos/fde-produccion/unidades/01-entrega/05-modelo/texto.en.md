---
original: 33011eeb8aeb
---
**Fictional case.** A delivery business’s assistant drafts replies to complaints. One comes out far too long, another quotes an old price and another says an order is on its way when it has already arrived. Someone suggests: “We need to train the model.”

Do all three failures have the same fix?

## Paste the data in by hand {ejemplo}

Take the reply with the old price. Add today’s list to what the model receives and try again.

**If it gets it right,** the data was missing and has to arrive on its own. A **tool** looks it up at that moment. If it’s buried among hundreds of documents, **RAG** searches before replying and passes along the pages that apply.

**If it still fails,** it had what it needed and misused it. Then you work on the **prompt**, the text with instructions and data that the model receives.

**Fine-tuning** trains a model further on examples of the task. It’s no help with a price list: every increase would mean training again.

## Do you need a model?

Adding up a debt, comparing dates or always sending the same text is a job for code or a template. It’s cheaper to test and gives the same result every time.

## Takeaway {llevarte}

==Before changing anything, read what the model received in the case that failed.== With that in front of you, ask whether you could have answered correctly.
