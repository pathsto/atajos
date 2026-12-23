---
original: f3e60dcca2ab
---
# Three bad replies, three fixes

- **What you need:** paper, and having seen how the assistant suggests a draft.
- **What you’ll have done:** a diagnosis for six failures, each with a test that could prove it wrong.
- **Time:** about 40 minutes. That’s an estimate we haven’t measured yet.

The fictional delivery business’s assistant receives a complaint, some data and an instruction. It returns a draft that a person reviews. These three came out wrong. They’re test questions, some outside the first version’s **scope**.

| Case | What the model received | What it wrote |
|---|---|---|
| 1 | The order, the notice “delivered 10:05” and “reply in 40 words or fewer” | The right status, in 130 words |
| 2 | Only the question “how much is a jug?” | A price nobody gave it |
| 3 | A copy of last night’s notices | “Your order is on its way.” It arrived today at 10:05 |

Before reading the explanation, cover the third column. In which cases could it have been right with what’s in the second?

## With the data and without it

You’ve already seen the two axes in “Building on systems that aren’t yours”: what the model needs to know and how it uses what it gets. Here you use them to diagnose.

In **case 1** everything was there. The form failed. Start with the instructions: an example of a short reply and a check that counts words and rejects long ones.

In **case 2** the price list was missing. No instruction about tone will make it appear. A one-page list can go in whole. Hundreds of documents won’t all fit. That’s when **RAG** makes sense: before each reply, a search brings in the few pages that apply.

In **case 3** the data was there, but stale. It takes a **tool**: a query to the app at the moment of replying. Copying the notices once a day would repeat the failure every morning.

## When to consider fine-tuning

Consider it when the form fails and instructions aren’t enough. Picture a different task: writing reports in a house format that the model keeps losing, even after you’ve explained it and shown it several good ones. **Fine-tuning** may help make the format more consistent there. It doesn’t work as a price list: you’d have to train again every time a price changed.

## When you don’t need a model

A customer asks how much they owe. It’s 2 jugs at 2,400 pesos and they paid 1,000. The sum is 2 × 2,400 − 1,000 = 3,800. Code does it, and the model, if you use one, only writes the sentence around the calculated result.

If a fixed message such as “We got your complaint” is enough, use a template.
