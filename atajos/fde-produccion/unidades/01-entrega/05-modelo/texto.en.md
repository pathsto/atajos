---
original: df7c0e38ad1b
---
**Fictional case.** A delivery business’s assistant drafts replies to complaints. One comes out far too long, another quotes an old price and another says an order is on its way when it has already arrived. Someone suggests: “We need to train the model.”

Do all three failures have the same fix?

## Look at what it received {ejemplo}

If the right data was in the input and the model misused it, try better **instructions** and examples in the **prompt** first.

If it lacked a document, supply it. When there are many, **RAG** finds the useful passages and adds them before answering. If the data changes all the time, give it a **tool** to look it up.

**Fine-tuning** trains the model on examples. Consider it later, for behavior that keeps failing despite good instructions.

## Do you need a model?

Adding up a debt, comparing dates or always sending the same text is a job for code or a template. It’s cheaper to test and gives the same result every time.

## Takeaway {llevarte}

==Before changing anything, read what the model received in the case that failed.== Paste in the missing data by hand: if it now gets it right, the data was the problem.
