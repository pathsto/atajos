---
original: cc464d75e889
---
# A case: Renata and the refrigerators

This reading explains what a Forward Deployed Engineer (FDE) is, where the job came from and what problems it brings. By the end you’ll be able to read a job posting and say which part of this work it’s asking for, and to notice when the name is covering for something else.

**Time:** about 17 minutes of reading. The six questions take another 10 to 15. These are estimates: we haven’t timed them with readers yet. Three places are marked as good points to stop. If you can’t answer a question, go back to the section, close it and try again before looking at the answer.

**Fictional case.** A company maintains refrigerators and cold rooms for shops: butchers, corner stores, a couple of ice cream parlors. It uses scheduling software to share out the visits among its technicians. Osvaldo, the operations manager, writes to the company that sells him that software: “We want an AI that optimizes the routes.”

The software company could answer with a demo, a quote or a “we’ll put it on next year’s list.” It sends Renata. For a few months, Renata will work with Osvaldo’s people, watch how visits get assigned, program whatever is needed inside their systems and not leave before they can use it on an ordinary Tuesday without calling her. Then she’ll go back to her company with a list of things the product didn’t know how to do.

Renata is a **Forward Deployed Engineer**, or FDE. The five readings in this shortcut follow her case. The exercises use a different one, a soda and water delivery business, so that you have to think it through again rather than copy.

## A definition you can decide with

“Forward deployed” is a military expression: something placed out in front, near where things happen.

This is the definition we use. It’s our own, and it gathers what the sources we read have in common:

> An FDE writes software that a customer uses in real work, under that customer’s conditions, and answers for the result. They do it from the company that sells the product, and what they learn goes back into that product.

It has four parts, and each one leaves something out:

- **Writes software.** Someone who only recommends what to build is doing another job.
- **Used in real work**, which the trade calls **production**. A demo with made-up data hasn’t got there yet.
- **Under the customer’s conditions:** their old systems, their permissions, their busy people. Someone programming in their own office with clean data has different problems.
- **Goes back into the product.** This is the most disputed part. Further down you’ll see that it often doesn’t happen.

A definition like this won’t tell you what the job is like at each company. It helps you ask which of the four parts is missing when somebody uses the name.

## Where it came from

The job is associated with Palantir, a data analysis software company that started out selling to US intelligence and defense agencies. Its job posting says it pioneered the model. That’s the company talking about itself, although on this point the outside sources we read agree.

The starting year is less clear. The Pragmatic Engineer, Gergely Orosz’s newsletter, puts it in the early 2010s. Another guide, from a company that sells interview preparation, says 2009 and links it to two products, one of which only came out in 2016. First Round, a venture capital firm, says “nearly two decades.” We’ll settle for “around 2010” and not try to be more exact.

Our reading of why it came about is this: an intelligence agency is unlikely to explain to a supplier how it works, or to send over its data. To find out what it needed, you had to be inside. And once inside, it helped if the person looking at the problem could program the solution right there, because every trip back to the office cost time.

Palantir split its engineering in two. It called the product team “Dev,” and the people who went out to customers “Delta.” The company sums it up on its own blog: a Dev works on one capability for many customers, and a Delta works on many capabilities for one customer. According to Orosz, until 2016 it had more FDEs than software engineers. That year Foundry came out, a product that brought together much of what kept repeating from one customer to the next, and many of them moved over to build it.

Ted Mabrey, who works at Palantir, tells the origin through a comparison made by its chief executive. In a good French restaurant the waiter is part of the kitchen: they know the dishes from the inside and, if you pick the wrong wine, they tell you. The FDE would be that waiter. It’s a lovely image. It’s also the company’s version. Mabrey himself says they were criticized for a long time for working this way, and argues that the criticism was wrong. Further down we look at it through other sources.

## Why it came back with language models

There’s another way to sell software: one product, the same for everybody, that customers set up themselves. Next to that, the FDE looks like an expensive oddity. Between 2025 and 2026, though, the name began turning up in many postings.

There are figures for that growth, and they have limits. In September 2026 Fortune reported, using Lightcast numbers, that postings asking for FDEs grew more than 1,000% between January and August compared with the same months of 2025. Over that period, tech postings as a whole grew 13%. A percentage like that may start from a small base. It also counts published postings: it doesn’t say how many people got a job, or how many of those jobs already existed under another name.

Why now? The explanations we found agree on three points. They’re arguments from people in the business, not measurements.

**A language model is good for almost anything, so on its own it solves nothing in particular.** A billing program arrives with someone’s decision about what an invoice is. An **LLM** (large language model) takes in text and gives back text. Somebody has to decide what data it sees, what it can do with it and how anyone will know whether the answer was right. The founder of Serval, who is building an FDE team, puts it this way in First Round: the limit is no longer what the software can do, but having someone steer it toward a task.

**The distance between the demo and real use is longer than it was.** An assistant that gets three prepared questions right wins over a whole table. Monday’s messages, badly typed and with stale data, are another story. That distance gets covered with the customer, because the customer has the hard cases.

**Big companies buy by their own rules.** Permissions, audits, data that can’t leave a server. A product that can’t get through all that won’t be used, however good it is.

The companies that make the models built teams of their own. OpenAI’s, according to Orosz, started in early 2025 with two people and had more than ten by August of that year. In the postings we read on December 23, 2026, OpenAI asks for ownership from the first discovery work through to production, and measures success by adoption and by the effect on the customer’s work. Anthropic asks for applications built inside customers’ systems, and for the patterns that repeat to be written down. Postings change: if you look today, they may say something else.

> **Good place to stop.** When you come back, try to say the four parts of the definition from memory. What follows shows the work up close.

## Where the hours go

**Fictional case.** After three weeks with the refrigeration company, Renata looks at where the last 40 hours went:

- **13 hours programming.** A short program that compares shops listed twice, and an ugly screen that says which part each of tomorrow’s visits might need.
- **11 hours beside someone who’s working.** Nearly all with Miriam, the coordinator, who takes the requests and decides which technician goes where. Miriam answers the phone, checks the schedule and asks a technician over the radio whether he has any door seals left. The schedule has nowhere to record door seals. Renata writes that in her notebook and doesn’t suggest anything.
- **7 hours getting a permission.** Iván, who runs the systems, wanted to know who else was going to see the visit history, and asked for the answer in writing. He’s right.
- **5 hours showing and fixing.** Miriam found three mistakes in five minutes. Two were the program’s. The third was a rule nobody had mentioned: you don’t visit butchers on Fridays.
- **4 hours writing and talking to her own company.** Gustavo, from product, found out that there’s a second customer that needs to record parts in the schedule.

Two thirds of the time wasn’t programming. The split is made up, and it resembles what the sources describe, though they differ a lot from one another. In 2019, on Palantir’s blog, one employee described spending a couple of days a week at the customer’s, between meetings, watching over what was already running, fixing and deploying. Another person said theirs changed from month to month. Nabeel Qureshi, who worked there for eight years and says he’s optimistic about the company, talks about three or four days a week. In the postings, travel goes from about 25% of the time at Palantir and Anthropic to as much as 50% at OpenAI.

Orosz divides the work at OpenAI into three moments: understanding the problem, with a few days at the customer’s; agreeing with its users how to judge whether it works; and delivering. In that order, the measure of success shows up before the finished product does. You’ll meet that again in every reading.

## Five jobs that look alike

Five different people could sit at Osvaldo’s table. Asking what they know won’t tell them apart, because their skills overlap. Ask what they leave behind, finished, and who they answer to.

| Role | What they leave finished | What they answer for |
|---|---|---|
| Product software engineer | A feature every customer uses | That the product is useful and can be maintained |
| Sales engineer | A demo and technical answers before the purchase | That the customer knows what it’s buying |
| Solutions architect | A design for how the systems fit together, and advice | That the design is possible and correct |
| Consultant | A diagnosis, a recommendation or a custom system | Whatever the contract with that customer says |
| FDE | Software running at the customer’s | That it gets used, and that the product learns from it |

The table separates things that mix in practice. At OpenAI, according to Orosz, solutions architects advise and rarely write code on the customer’s infrastructure; at other companies they do almost the same as an FDE. At Ramp, FDEs sometimes come in before the sale, which would be the sales engineer’s ground. And there are consultants who program and stay for years.

The hardest difference is with the consultant. A consultant and an FDE can write the same program for the same customer. What changes is who pays for doing it again. For a consulting firm, a next customer who asks for nearly the same thing brings another contract. A product company is better off if the second time costs less than the first, because it sells licenses. Thomas Otter, who spent years working in business software, takes it to the money: when an FDE’s hours are billed, their attention ends at that customer’s project, and the product comes second.

> **Good place to stop.** When you come back, think of a job you know and place it in the table by what it leaves finished, without looking at the job title.

## What changes from one company to another

The same title covers very different jobs. Vinoo Ganesh, who passed through Palantir and now runs a company that sells tools for this kind of work, wrote in September 2026 that the same two words are being used for jobs that have nothing to do with each other. Kabir Sial, an investor and also a former Palantir FDE, separates two in a column for CIO magazine: the one who builds product with the customer, and the one who gets a platform running at several accounts at once. He thinks most companies are better off with the second.

These are the things that change your days the most:

- **How many customers.** Having just one for months lets you get to know the problem in depth. With five to ten per person, which is what Sial describes for the second kind, the work looks more like configuring and answering.
- **Who you report to.** If it’s sales, the pressure is to close or renew. If it’s product, it’s to find what repeats. Ganesh gives this a lot of weight, and it makes sense: somebody decides what happens when the two collide.
- **Who pays for your hours.** If the customer pays for them separately, it has a right to decide what they’re used for.
- **What you can touch.** An FDE may be able to change the core product, build separate modules or only configure. If it’s only the last, the name is too big for it.
- **What happens after delivery.** At some companies the FDE handles failures. At others everything goes to support.

A posting almost never answers all five. They make good interview questions.

## The tension: this customer or all of them

**Fictional case.** In the second month, Osvaldo asks for the schedule to calculate the technicians’ commissions. It’s reasonable, Renata could program it in two days, and he’d be happy. Gustavo, from product, asks how many other customers pay commissions with that formula. None that anyone knows of.

Here’s the conflict that comes with the job. If Renata always says yes, the company ends up maintaining a different system for each customer. If she always says no, she stops finding out what the product doesn’t solve, which is what she was sent for.

The sources disagree about how hard to resist.

**Mabrey** defends going past the agreed scope. For him, an FDE has to want to get into the problems next door, because that’s where the value nobody had asked for turns up. He also says that some products needed ten to twenty custom versions before anyone understood what the common shape was. That’s the opinion of someone from a company where that road worked out.

**Marty Cagan**, of the Silicon Valley Product Group, which advises product teams, looks at the opposite risk. Sending engineers to customers is a great way to discover what to build, as long as several are visited to make a single product. A company with nothing but FDEs would end up maintaining thousands of custom solutions. Palantir escapes that, he says, because another part of the company turns what they learn into a platform.

**Ramp**, from what it told Orosz, looks for a middle ground: take one customer’s request, find the general version and build that. The example it gives is a per diem feature made for one customer that others went on to use.

You can put the three positions in order by asking what stage the product is at. Early on, nobody knows what the common shape is, and custom work is how you find out. With a mature product, every exception gets maintained for years. That way of ordering them is ours.

In our case, Renata doesn’t program the commissions. She offers Osvaldo an export with the visits per technician, which he can take to the spreadsheet he already uses for the calculation. The export is useful to others. Osvaldo is half satisfied, and that’s a possible outcome too.

> **Good place to stop.** When you come back, try to say what you’d answer Osvaldo if he insisted on the commissions.

## The criticisms, taken seriously

**“It’s consulting under another name.”** Sometimes that’s true, and it can be checked. Ganesh suggests looking at whether what was learned comes back to the company: if every project ends at the customer’s and nobody changes the product, that’s a services team with a fancier title. Consulting is legitimate work. The trouble starts when the company tells its investors, its employees or itself that it’s building a product.

In 2026 Orosz added a note to his article that lowers expectations: in practice, most FDEs don’t seem to contribute to the platform. He describes the real job as a mix of AI solutions architect and product engineer. So the fourth part of our definition is what the model promises, and it’s worth asking about rather than assuming.

**“It doesn’t scale.”** Marc Andrusko, of the investment firm a16z, wrote in January 2026 about the startups copying Palantir. He warns that many will end up as consulting firms for one industry, with a consulting firm’s margins. He recommends deployments with an end date, and watching whether the effort per customer falls over time. On Palantir’s side, Qureshi recalls that in 2023 its gross margin was around 80%, against 32% at Accenture, which for him shows it stopped being a services company. The two arguments can both hold: one company pulling it off doesn’t tell you how many tried and fell by the wayside.

**“It leaves the customer depending on one person.”** This one is ours. A custom system made by somebody brilliant who then leaves is a debt for whoever receives it. Ganesh tells of a stopgap of his own, a file with his name on it, that was still in use a year later. A good part of this shortcut is about keeping that from happening: runbooks (guides to resolving a known failure), handover, people at the customer’s who can carry on alone.

**“It burns people out.”** There’s travel, two teams with different interests, and little separation between weekdays and weekends when something breaks. We found no good data on turnover or burnout in this job. If you’re interested in the work, ask.

## How to use all this

With what you’ve read, you can look at a job or a project and place it. We suggest four questions, in this order:

1. **Who writes the code the customer uses?** If nobody on this team does, it’s advice or sales.
2. **What happens the day after delivery?** Who responds if it fails, and for how long.
3. **What changed in the product because of the last customer?** Ask for an example with a name. “We share learnings” isn’t one.
4. **Did the second similar customer cost less than the first?** If nobody knows, there’s no way yet to say whether it’s product or service.

No answer makes a job bad. They tell you how you’ll be spending your days.

Back to Osvaldo and his “AI that optimizes the routes.” Before arguing about which role is needed, there’s a more urgent doubt: whether the routes are the problem. The reading on understanding the request is about that. The shortcut’s first exercise, the morning in the delivery business’s office, has you look at the same thing with data that isn’t Renata’s.

## Further reading

The links are in the shortcut’s sources, under these titles.

- **“What are Forward Deployed Engineers, and why are they so in demand?”**, Gergely Orosz, August 2025. The best way in: interviews with several companies, and a 2026 update that argues with his own article.
- **“Sorry, that isn’t an FDE”**, Ted Mabrey, September 2024. The case for the model, from inside Palantir. Read it looking for which costs he admits and how he justifies them.
- **“Forward Deployed Engineers”**, Marty Cagan, September 2025. Short, and against confusing a product with custom solutions. It’s good to read right after the previous one.
- **“How to Become a Forward Deployed Engineer in 2027”**, Shubh Jain. A workbook with exercises to prepare for the job. Its order and purpose are different from this shortcut’s.
