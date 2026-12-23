---
original: d1828ccbb022
---
# Building on systems that aren’t yours

This reading is about three technical decisions that come up in almost any work with a customer: how to join data nobody meant to be joined, how to repeat a process without doing harm, and when a language model adds something. By the end you’ll be able to say what test you’d need before trusting each one.

**Time:** about 16 minutes of reading. The six questions take another 10 to 15. These are estimates, not timed. Two places are marked as good points to stop. If you can’t answer a question, go back to the section, close it and try again before looking at the answer. You don’t need to program to follow it; terms are explained as they appear.

**Fictional case.** Renata, the FDE, works for a customer that maintains refrigerators for shops. They agreed to spend six weeks trying a daily list: for each of tomorrow’s visits, which part to load in the van. The list suggests, and Miriam, the coordinator, decides. The numbers are made up.

## Data tells you how people used to work

Renata needs to bring together three places: the schedule, with the visits; the storeroom’s spreadsheet, with the parts that went out; and the accounting system, with what was invoiced. Each one is fine for what it was made for. The problems show up at the joins.

For each piece of data, it’s worth knowing its **source of truth**: the system that wins when two disagree. No system wins on everything. The schedule wins on the time of the visit. The storeroom’s spreadsheet, on which part went out. If nobody decided beforehand, the code will decide, depending on which one it reads last, and nobody will find out.

Vinoo Ganesh writes that much of an FDE’s work is discovering that one thing has four names in four departments. It happens the other way round too. In our case, “unit” is a refrigerator to the technicians and a business unit to administration. Two fields with that name join without errors and give you nonsense.

Gaps are worse than errors. Ganesh tells how, at a bank, blank dates were turning into January 1, 1970, day zero for many systems. Nobody saw it until the program tried to make 2.3 million groups by date and crashed. They were lucky: a failure that blows up gets noticed. The same false date inside an average would have given a believable number.

A general rule follows. **A missing value has to stay missing** at every step, along with the reason if it’s known. Filling it in with zero, with today or with the last value is a decision, and it should be made by someone who knows what the data will be used for.

Is it better to fix data at the source or in the program that joins it? At the source, it’s fixed for everyone, and you have to win over people who never asked you for anything. In the program it’s quick, and the correction stays hidden in a place only you know about. For a pilot the second is usually enough, on one condition: every correction is written down and can be counted. If the list of corrections grows every week, the problem is at the source.

## Are they the same one?

The schedule says “Ruta 5 Butchers, 1200 Belgrano.” The accounting system says “R. 5 Meats Ltd., 1202 Belgrano.” Deciding whether two records are about the same thing is called **record linkage**.

If both systems shared an identifier, that would be the end of it. Since they don’t, there are two paths.

**Rules.** “Same street, house numbers less than 10 apart and same refrigerator model.” People can understand them, you can discuss them with Miriam and they always fail the same way. They break on cases you didn’t imagine.

**Probabilities.** The classic model, by Fellegi and Sunter, gives each match a weight. Splink, an open library from the British Ministry of Justice, explains it with two questions. If the two records are about the same thing, how often does this field match? That tells you about data quality. And if they’re about different things, how often does it match anyway, by coincidence? A matching city says little. A matching serial number says a lot.

With a few thousand records and someone who knows the customers, rules and a review by hand are usually enough. Probabilities win when there’s too much to look at, or when no field is enough on its own.

Both paths go wrong in two ways, and the costs aren’t the same. **Joining too much** mixes two shops: the technician arrives with the part for another refrigerator, and one customer’s history shows up under another’s. **Joining too little** leaves one shop split in two: part of its history is lost. Lowering one usually raises the other. You have to choose which hurts more, and that depends on the use. For suggesting parts, some lost history is tolerable. For invoicing, neither is.

Renata joins 300 units using rules. She checks 50 chosen at random and finds 6 joined wrongly, or 12%. If the sample matched the whole exactly, there would be about 36. With 50 cases you can’t be that precise: the 95% interval, calculated with Wilson’s method, goes from 6% to 24%. That’s between 17 and 71 units. For a decision, that’s enough. Even in the best case it’s too many to use that join without someone reviewing it.

Notice that checking a sample of the joins that were made only finds the ones that shouldn’t be there. To find the missing ones you have to look at the records left on their own. It’s a common oversight, because nobody’s looking at those.

> **Good place to stop.** When you come back, think of a piece of data you keep in two places, such as a contact on your phone and in your email. Which one wins when they disagree? If you program, you can do “Every order with its backing” now and come back.

## Doing it twice without anyone noticing

Every morning, Renata’s program writes a note in the schedule for each visit. One Monday it sends the note for visit 212 and the schedule doesn’t answer. Was it written?

There’s no way of knowing from this side. When the **timeout**, the longest you’ll wait, runs out, that doesn’t mean the operation didn’t happen. The request may have been lost, or the answer may have been. If Renata doesn’t retry, the note may be missing. If she does, there may be two.

The way out is for repeating to change nothing. An operation is **idempotent** when doing it several times leaves things the same as doing it once. The HTTP standard defines it this way for the methods that ask for content to be stored at a given place, or deleted: “the note for visit 212 is this” can be repeated. “Add a note” can’t.

When the operation is one that adds, you give it an identifier. Whoever makes the request sends a key, and whoever receives it remembers the ones already carried out. Two decisions here look like details:

**Where the key comes from.** A tempting idea is to calculate it from the content: if two requests are identical, they’re the same one repeated. The Amazon team that wrote about this prefers that the requester supply it, because two identical requests can be intentional. A shop may order two identical door seals on the same day because it has two refrigerators.

**When it gets recorded.** Storing the key and making the change have to happen together, or not at all. If the change is made first and the program crashes before storing the key, the retry repeats it. The other way round, the retry believes it was already done, and the change is lost.

Keys expire, too. In the documentation we read in December 2026, Stripe warns that those of its first version can be deleted after 24 hours. A retry three days later could count as new. Look for that time limit in any service you use.

Retrying also costs the other side something. If a system is slow because it’s overloaded, getting everything again sinks it further. Amazon describes the extreme case: five chained services that each try three times can multiply by 243 the requests reaching the last one. It advises waiting longer and longer between attempts, adding a random delay so they don’t all come back at once, and retrying at a single level. At a small customer’s, the system you knock over may be the one they use to answer the phone.

There’s one question retries don’t settle: what to do if it never answers. At some point you have to stop, record what was left unconfirmed and tell a person. The exercise on repeating without duplicating has you program the part about keys, using the delivery business’s orders.

## Do you need a model?

At last Renata has a table with visits, units and parts. Before calling a model she tries something simpler: for each refrigerator model, suggest the two parts most used in the past year.

Zinkevich, of Google, opens his rules of machine learning with that advice: don’t be afraid to launch without it. Anthropic says something similar about language models: look for the simplest solution, and add complexity once it’s shown to improve things. Coming from a company that sells models that carries some weight, although saying it doesn’t cost them much either.

Zinkevich adds the other side. A simple rule is fine; when the rules turn into a tangle of exceptions, a trained model is easier to maintain. Simple doesn’t always win. It wins for as long as it stays simple.

Where does an **LLM**, a language model, add something? Where the input is free text that varies more than you can list, and an error can be caught before it does harm. The requests say “makes a little noise and then stops,” “not cooling at the bottom,” “dripping.” The table of common parts ignores those phrases. A model can read them.

Where is it a poor choice? Where there’s an exact answer that can be calculated, such as adding up stock. Where the same input must always give the same output. And where nobody will be able to tell that it’s wrong.

Renata’s solution uses both. The code puts together the list of parts **compatible** with that refrigerator model, because that’s in a catalog and nobody has to guess it. The model reads the request and puts that list in order. It can’t propose something from outside, because the code throws away whatever isn’t on the list. The part that can fail is now small, and on the side where Miriam can see it.

> **Good place to stop.** When you come back, answer without looking: which part of the suggestion does the code decide, and which does the model? What’s gained by separating them? If you program, you can do lessons 3 and 4 now and come back.

## What the model sees when it answers

A model doesn’t know the customer. What it knows about the case is what it receives at that moment, and that’s called **context**: the instructions, the data, the examples and whatever has been said so far. The **prompt** is the part you write.

With a bad answer, start with one question: with what it had in front of it, could a person who knows the trade have answered well? If not, information is missing. If so, what’s failing is how it uses it. OpenAI’s accuracy guide arranges its advice along those two axes and points out that they aren’t a ladder you climb in order.

**When information is missing**, you have to get it there. If it’s short and always the same, it goes in the prompt. If it’s spread over many documents, a search brings back the relevant parts before each answer. That’s called **RAG**, retrieval-augmented generation. If it changes all the time, like the storeroom’s stock, it’s looked up on the spot with a **tool**, a function of the system that the model can ask to have run.

RAG adds one more place to fail. The search can bring back the manual for another refrigerator model, and the model will write a flawless answer with the wrong fact. That’s why the two are evaluated separately: first whether it brought back the right thing, then what was done with it.

**When the use is what fails**, you start with the instructions and the examples. A useful instruction is specific and can be checked. “Be accurate” says nothing. “If the request doesn’t mention any symptom, return an empty list” can be verified with ten cases.

**Fine-tuning** goes on training the model with your own examples. It helps it take on a form, a tone or a judgment that’s hard to describe. For teaching it facts it’s a poor choice: a 2023 study that compared the two on knowledge questions found that RAG gave better results than further training on those texts. Models have changed since then, and it’s worth looking again. There’s also a reason that doesn’t depend on the models: a fact that changes on Thursday would force you to train again on Friday.

Renata’s list uses little of this. The prompt holds the instructions, the text of the request and the compatible parts, which fit in full. The code looks up the stock on the spot, and no search is needed. Nor does it train anything.

**What about putting everything in the context, just in case?** Context windows have grown, and the temptation is strong. A 2023 paper known as *Lost in the Middle* showed that the models of that time made poorer use of whatever sat in the middle of a long text. Anthropic, in its 2025 guide to context, maintains that accuracy still drops as context grows, and recommends looking for the smallest set that’s enough. How much it drops in your case is something you find out by testing. Sending too much has two other costs that don’t depend on the model: you pay by the amount of text, and customer data travels that wasn’t needed.

## How you know it works

A model can give different answers to the same question, and a change to the prompt that fixes one case can break three others. Looking at a few answers and saying “it’s working” isn’t enough. An **eval** is a repeatable test: a set of cases, a way of deciding whether each result is any good and a record for comparing versions.

**Where the cases come from.** From reality, and above all from what failed. Anthropic suggests starting with 20 to 50. Renata takes 50 old requests where it’s known which part was needed. Separately, she adds another 20 where none was. Without those, a system that always suggests something would look very good.

**What it’s compared with.** The number alone says nothing. In the 50 requests, the right part appears among the first two this often:

| Method | Correct out of 50 | Empty lists in the 20 that needed nothing |
|---|---|---|
| Most-used parts, no model | 24 | 0 |
| Model with the text of the request | 33 | 14 |
| An experienced technician, reading the same thing | 35 | 16 |

The 33 looked low until the last row turned up. With what the request says, not even someone who knows the trade always gets it right. It’s a hint that going higher may take other information, such as a photo. It isn’t a proven ceiling: a single technician may have missed something. The last column shows what the 50 were hiding: the simple rule never stays quiet, and loads unneeded parts in all 20.

**Who decides whether it’s right.** When there’s a known answer, code compares. When it’s a piece of writing, the judge is a person, which takes time, or another model, which is cheap and has its quirks. A 2023 study found that a model acting as judge agreed with people more than 80% of the time, and also that it tended to prefer the answer shown first, the longest one and the one it had written itself. You can use one if you’ve first compared it with people on your own cases. Hamel Husain, who advises teams on this, insists on something less glamorous: read the data, always, even when the numbers look good.

**Which error matters.** An extra part in the van takes up room. Telling Miriam a part is compatible when it isn’t can ruin a unit. Counting them together in an average hides the second one. They go on separate lines with different demands: the first can fail quite a bit, the second has to come out at zero.

**What a zero tells you.** Suppose 50 cases had no serious errors. If the system failed seriously in 6 out of every 100, the probability of seeing none in 50 would be 0.94 multiplied by itself 50 times: 4.5%. So a failure rate of that size is already hard to believe, and one of 2% is still quite possible. The zero in the test isn’t a zero in reality. That’s why serious errors are also stopped with code, like the compatibility filter, and with a person who looks.

The exercise on the eval for the delivery business’s assistant has a case where the average goes up and the version shouldn’t ship. You’ll have a head start.

## What people still argue about

**Eval first or product first?** Anthropic recommends writing it early, because it forces you to define what getting it right means. Husain puts the emphasis elsewhere: he warns against generic evaluations and builds his own from failures seen in usage records. You can combine them: ten obvious cases before starting, and the rest as failures appear. Combining them is our suggestion.

**How much do you leave to the model?** An **agent** decides for itself which steps to follow. A **workflow** has its steps written in code and uses the model for some of them. The agent adapts to the unexpected and is harder to test, because it can take a different path each time. At a customer that’s just starting out, we prefer the workflow: when it fails, you can point to the step.

**Is it worth building something like this if next year’s model will do it by itself?** Some of the work on prompts may age quickly. The data joins, the keys that prevent duplicates and the test cases will still be useful with any model. If time is short, that’s the part to put it into.

Back to Renata’s list. It brings together three systems without inventing what’s missing, it can be run twice, it uses the model only where there’s text to read and it has a test that shows how often it’s right against two alternatives. Nobody has used it yet. The reading that opens the next stage is about what’s still needed before it can be used without anyone crossing their fingers.

## Further reading

- **“Making retries safe with idempotent APIs”**, Malcolm Featonby, Amazon Builders’ Library. Explains carefully why two identical requests may not be the same one. It’s Amazon describing its own decisions.
- **“The Fellegi-Sunter model”**, Splink documentation. The math of joining records, with examples. Read it if rules have stopped being enough for you.
- **“Rules of Machine Learning”**, Martin Zinkevich, Google. It’s older than language models, and a good part of it still holds. The first four rules are enough to start.
- **“Your AI Product Needs Evals”**, Hamel Husain. How an eval is put together from real errors, using the case of one of his clients.
