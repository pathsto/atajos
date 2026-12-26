---
original: 8c146ab4a3ab
---
# When five more requests turn up

- **What you need:** paper, a calculator and to have read “From the request to the problem”.
- **What you’ll have done:** six requests from one customer put in order, with the reason for each place.
- **Time:** about 60 minutes. That’s an estimate we haven’t measured yet.

A customer rarely brings a single request. Once word gets around that someone is doing things with AI, five more turn up. Somebody has to say which goes first, which waits and which doesn’t need a model.

The owner of the fictional soda and water delivery business adds three requests to the one about complaints:

- Questions about prices and hours should answer themselves.
- Find out which customers haven’t ordered this month.
- Guess how many water jugs to load each morning.

To put them in order we use three questions, one after the other. They’re our own proposal.

## 1. What’s the smallest thing that solves it?

A **language model** is useful when free text has to be interpreted or written. An **agent** goes further: the model decides which steps to take and which tools to use. Before you get there, there are options that are cheaper and easier to check:

- **Change the process.** Sometimes there’s a step too many, or nobody has made a decision.
- **Something they already have.** A product the customer pays for and half uses.
- **A query.** The data is stored and nobody has asked for it.
- **A rule or a template.** If this happens, do that.
- **A model in a single step,** and code in the others.
- **An agent,** when you can’t write down in advance which steps are needed.

Look at each step separately. With complaints, reading “nothing came” calls for a model. Finding the order in the spreadsheet is a query.

Seen this way, two of the owner’s requests change shape. Prices and hours are always the same: an automatic reply in the messaging app is enough. Finding out who hasn’t ordered is a query on a month of the spreadsheet.

## 2. Is it worth it?

Multiply how often it happens by how long it takes. Then subtract the time it will take to **review** the result, because that work is new.

Hours aren’t everything. There were 16 complaints in one week. At about 9 minutes each, that’s 144 minutes of office work: under two and a half hours. What weighs more is something else, the customer’s wait. The median was 85 minutes for the 15 that got an answer: half waited that long or longer.

Look at the **cost of an error** too: what happens if it goes wrong, who notices and whether it can be undone. Wrong opening hours can be corrected with another message. A payment to the wrong account, maybe not.

## 3. Can it start?

Three things are needed, each with a name and a date:

- **Access** to the data, given by someone who can give it.
- **Someone who knows what the right answer is** and has time to say so.
- **A person responsible** who decides when there are doubts and keeps this afterwards.

If one is missing, the request waits, however many hours it promises. That’s why adding up points isn’t a good idea: a 10 for volume doesn’t make up for access nobody is going to give. First check whether something is blocking it, and only then compare.

That’s why loading the jugs has to wait. The data we saw covers a single week, and nobody writes down how many jugs came back unsold. What can be done today is to start writing it down.

## The list ends up like this

| Request | What to use | Place |
|---|---|---|
| Answer complaints | A query, a model to read and write, a person who approves | First |
| Prices and hours | An automatic reply the app already has | This week, without a project |
| Who hasn’t ordered | A query on a month of the spreadsheet | Next, half a day’s work |
| How many jugs to load | Nothing yet: write down what comes back | Waits for a month of data |

“Waits” always comes with what has to change and who will change it. Without that, it’s a “no” nobody dared to say.

The order gets revisited too. If the office finds that correcting drafts takes as long as writing them, complaints lose first place.

## What others say

In 2019 the UK government published a guide that treats AI as one more tool and asks whether to build, buy or reuse. It predates today’s models and assumes you’ll train one on your own data. The guide to designing with AI from a team at Google argues that a simple rule is often enough, and that it’s easier to explain and maintain.

Anthropic, which sells models, also recommends ruling out the simplest options first. It speaks from projects with large companies, and one of its examples of “something that already exists” is a product of its own. A seller of models saying so doesn’t spare you from asking the question.
