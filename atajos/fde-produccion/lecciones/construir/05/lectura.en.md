---
original: c18d3793acf7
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

In **case 1** everything was there. The form failed. Start with the instructions: an example of a short reply and a check that counts words and rejects long ones.

In **case 2** the price list was missing. No instruction about tone will make it appear. A one-page list can go in whole. Hundreds of documents won’t all fit. That’s when **RAG** (retrieval-augmented generation) makes sense: before each reply, a search pulls from the folder the few pages that apply, and the model answers with them in view.

In **case 3** the data was there, but stale. It takes a **tool**: a query to the app at the moment of replying. Copying the notices once a day would repeat the failure every morning.

OpenAI’s guide to accuracy separates the same two axes: what the model needs to know and how it behaves. It recommends starting with the **prompt**, the text with instructions and data the model receives, and looking at why each case failed before choosing.

## When to consider fine-tuning

**Fine-tuning** trains a model further on examples of the task. Picture a different task: writing reports in a house format that the model keeps losing, even after you’ve explained it and shown it several good ones. Fine-tuning may help make the format more consistent there. It doesn’t work as a price list: you’d have to train again every time a price changed.

## When you don’t need a model

A customer asks how much they owe. It’s 2 jugs at 2,400 pesos and they paid 1,000. The sum is 2 × 2,400 − 1,000 = 3,800. Code does it, and the model, if you use one, only writes the sentence around the calculated result.

Anthropic advises looking for the simplest solution and adding complexity only when it improves the outcome. If a fixed message such as “We got your complaint” is enough, use a template.
