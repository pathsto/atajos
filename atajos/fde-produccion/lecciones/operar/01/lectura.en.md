---
original: de47eaaecd14
---
# What a finished system still needs

This reading is about what it takes for a system to be truly used and to keep running afterwards: what it can touch, what data it sees, how it’s released little by little, how you know it failed and who ends up with it. By the end you’ll be able to look at a system that’s ready to deliver and point out what’s missing.

**Time:** about 17 minutes of reading. The six questions take another 10 to 15. These are estimates, not timed. Three places are marked as good points to stop. If you can’t answer a question, go back to the section, close it and try again before looking at the answer.

**Fictional case.** Renata, the FDE, has finished the tool that suggests which parts to load for tomorrow’s visits, at a company that maintains refrigerators for shops. The numbers are made up.

## Who the program is

Iván, who runs the systems, asks which user the tool will connect as. The quickest thing would be to use Miriam’s, which already has everything enabled. Renata says no, and her reasons put the whole subject in order.

If the program goes in as Miriam, it can do everything she can, including deleting a visit. The history won’t tell apart what she did and what the program did. And if somebody changes that password, the tool goes dark without warning.

The program needs its own identity and only the permissions it uses: reading the schedule and adding notes, as agreed at the start. This is known as **least privilege**. It applies to any system, and it matters more when there’s a language model inside, because you can’t foresee everything it’s going to ask for.

OWASP, a foundation that publishes open security guides, calls giving too much **excessive agency**, and separates three forms:

- **Too many functions.** You gave it a tool that reads and writes when it only needed to read.
- **Too many permissions.** The function is the right one, and the account it connects with can get into other areas.
- **Too much autonomy.** It carries out, with nobody confirming, something that should be confirmed.

Checking them separately helps, because they’re fixed in different places. The first is fixed in the code. The second is fixed by Iván. The third is discussed with Osvaldo, the manager.

OWASP also recommends that the check be made by the system on the receiving end. Writing “don’t change visits” to the model steers its behavior. If the account can’t change visits, that prevents it, even when the model gets it wrong. The lesson on permissions and security review lets you hunt for these mistakes in a case.

## Data about people

The requests have names, addresses and sometimes the personal phone number of whoever runs the shop. Those are **personal data**: they’re about someone who can be identified. Argentine law also covers data about companies, so a shop’s name counts too.

What follows explains ideas for working with care. It isn’t legal advice: on a real project, ask whoever handles legal matters at both companies. We use two laws as examples. If the customer or the people are in another country, look at the laws there.

The most useful idea is **minimization**: using only what’s needed for the stated purpose. Argentina’s Law 25,326 requires data to be adequate, relevant and not excessive (article 4). The European regulation, the GDPR, has an equivalent principle (article 5). To guess a part you need the model of the unit and the description of the fault. You don’t need the shopkeeper’s name.

Taking out the name and leaving a customer number helps, and has a limit. With another table, you can find out again who it is. That’s called **pseudonymizing**, and under the GDPR the data is still personal for whoever can link it back. Deleting a column isn’t enough either: in the free text somebody may have written “ask for Marta, she lives above the shop.”

The second idea is that **the data isn’t yours to use for something else**. Renata’s company handles it on the customer’s behalf. In Argentina, article 25 says that whoever processes data on another’s behalf can’t use it for a purpose other than the one in the contract, or pass it on to others, even just for storage, and that on finishing they have to destroy it unless expressly authorized. In Europe, whoever does that work only follows documented instructions from the party responsible (article 28). So “taking a few requests to improve the product” isn’t Renata’s decision, however good the idea is.

An outside model adds a third party. Sending it the text of a request means passing data to another company, often in another country. It can be an obstacle: Argentine law prohibits, with exceptions, transferring data to countries without adequate protection (article 12). That’s why adding a model provider is raised and agreed with the customer before the first request is sent. The specific questions are what’s sent, where it’s processed, how long it’s kept and whether it’s used for training. The answer varies with the provider and the contract, so that’s where you look, and you note the date.

## When the text brings orders

A model receives Renata’s instructions and the shop’s request as a single text. If the request contains something written like an order, the model may obey it. That’s called **prompt injection**.

The usual comparison is with SQL injection, an old attack on databases that’s solved by separating orders from data. The NCSC, the British cybersecurity center, published an article that advises against the comparison. In a database the separation exists and can be enforced. In a language model there’s no such border: it’s all text from which it predicts what comes next. That’s why the author argues that it may never be fully solved, and that if a system can’t tolerate the risk that remains, it may not be a good use for a model.

That changes the design question. Instead of “how do I make sure it never believes somebody else’s text?”, try “**if it does believe it, what can happen?**”

There are filters that detect attempts, and ways of marking which part is data. They lower the frequency and are worth using. They can’t be presented as a guarantee. What puts a ceiling on the damage is outside the model:

- **Lower the permissions when reading someone else’s text.** The NCSC article passes on a rule that’s easy to remember: while the model is processing something from a person, it should have that person’s permissions. One shop can’t see another’s history; so neither can the model while it’s reading that shop’s request.
- **Cut the path to action.** A 2025 paper by several researchers proposes a principle: once the system has read text it doesn’t trust, that text must not be able to trigger any action with consequences.
- **Validate the output with code.** If only parts from the compatible catalog are accepted, any other answer is thrown away, whether it comes from a mistake or from bad intent.

Look at how Renata’s tool turns out. The model reads requests written by strangers. It has no tools, it doesn’t see other customers, and its answer can only be an ordering within a closed list. In the worst case, someone manages to make a van carry a useless part. That can be understood, tolerated and written down in a security review.

> **Good place to stop.** When you come back, think about what would change in the worst case if the tool could also send messages to the shops.

## Releasing little by little

So far the tool has run in tests. Now it’ll be used by people in a hurry, with new requests. A **gradual rollout** means exposing one part first, watching, and only then widening.

Large services do it with a **canary**: the new version gets a portion of the traffic for a while. Google’s book on reliability gives the sum that justifies it. If the new version fails in 20% of cases and receives 5% of the traffic, 1% of the total fails. The same text sets the condition: the portion has to be representative and last long enough.

That condition is the one a small customer doesn’t meet. In our case there are 24 requests a day. A 10% canary would receive about two. If there were a serious failure in 2% of cases, having a 95% chance of seeing it at least once would take 149 cases. At that rate it’s 62 working days, about three months.

With few cases, a different ladder works better:

1. **In *shadow mode*, alongside what’s already done.** The tool runs on every request and nobody uses what it says. It’s compared with what happened. The same 149 cases come in within a little over six working days, without anyone working from a wrong suggestion. It doesn’t show how people react when they use it. You’ll practice it in “Testing it alongside the real work”.
2. **With a person deciding.** Miriam sees the suggestion and accepts or changes it. This shows whether it’s useful.
3. **With part of the team.** The technicians of one area, for two weeks. You choose an area similar to the rest; the most enthusiastic technician’s would give a nice result that isn’t much use.
4. **With everyone.**

Each step needs three things in writing before you climb: what’s being watched, which value makes you go back and who decides. You also have to have tried going back. An off switch nobody has ever pressed is an assumption.

GOV.UK follows a similar idea for public services. In the phase it calls beta, it opens to a small group first, and asks for the previous way to be kept running in the meantime. Keeping the old spreadsheet at hand for another week looks untidy, and it’s what makes going back possible.

## The person who approves

Much of the above rests on Miriam looking. How far can you rely on that?

Less than it seems. A review of 74 studies published in 2012 in a medical informatics journal deals with **automation bias**: the tendency to rely too much on what a system proposes. Among the factors involved it names workload and lack of time. Ben Green reviewed 41 policies requiring human oversight of government algorithms, and concluded that people don’t manage to perform that check as expected. He adds something uncomfortable: those policies can give a false sense of security and let vendors and agencies avoid responsibility. We read only the abstract of both papers.

It doesn’t follow that Miriam should be taken out. What comes next is our own suggestion for designing her review:

- The suggestion says **what it’s based on**. “Door seal: the request says it’s dripping, and it was last changed three years ago” can be argued with. The code puts the reason together, from words copied out of the request and the date in the history, so the model still doesn’t write free text. In our view, “Door seal, 87%” on its own isn’t enough to argue with. The 2012 review names updated confidence levels among the things that can reduce the bias, so showing them as well as the reason may help.
- Rejecting is as easy as accepting.
- She doesn’t have to look at 24 that are all alike. The doubtful ones go first.
- It’s measured. If she accepts 100%, either the tool is perfect or she’s stopped looking. You can find out by going over a few of last week’s with her.

Nor does the person replace what code can do. Anything with an exact answer gets checked automatically. Miriam is left with what takes knowledge of the trade.

## Finding out before the customer does

The parts catalog was updated and nobody said so. Since that morning, the suggestions make no sense. There are no errors anywhere: the tool answers fast and in the right format. How does Renata find out?

**Observability** is being able to answer questions about a system by looking at it from outside, including questions you didn’t foresee. The documentation of OpenTelemetry, an open project, describes three kinds of signal. **Metrics** are numbers over time, such as how many suggestions were accepted today. **Logs** are records of things that happened. **Traces** follow one case through every step. In this case, the metric warns that something changed, the trace shows at which step, and the log says what it received.

For the metric to warn you, it has to be well chosen. Google’s book separates **symptom** and **cause**. The symptom is what the person using the system suffers; the cause is what brings it about. For waking someone up, use symptoms. “The server is using 80% of its memory” may not matter to anybody. “The list wasn’t there at seven” matters to Miriam. The same chapter warns that when there are too many alerts, people stop reading them.

Systems with models have a failure of their own: the flawless wrong answer. No technical check detects it. Seeing it takes signals from the work itself: how many suggestions Miriam changes, how often a loaded part came back unused.

There’s a conflict every project has to resolve. The NCSC advises logging a good deal, perhaps the full input and output, so that abuse can be detected. OWASP’s logging guide advises keeping personal data out of there, or masking it. Both are right, because they protect different things. **We suggest** separating: an everyday usage record, with identifiers, times and results, that the team sees; and the full text elsewhere, for a few days, open to two people, with a reason noted each time it’s opened.

> **Good place to stop.** When you come back, say in your own words how a symptom differs from a cause, with an example that isn’t about computing.

## What it really costs

When people talk about the cost of a system with AI, they usually look at the price of the model. Let’s do the sum for our case, with made-up prices.

There are 480 requests a month, three calls to the model per request and one US cent per call. Total: $14.40 a month.

Miriam takes two minutes to review each suggestion: 16 hours a month. Maintaining the tool, between updating the catalog and looking into failures, takes about 6 hours. That’s 22 hours of people’s time.

On the other side, avoiding half of the second visits caused by missing parts would save 40 and a half hours. That leaves 18 and a half in its favor. If only 15 visits of an hour and a half were avoided, that would be 22 and a half hours: it barely breaks even. That’s where the threshold Renata gave Osvaldo before starting comes from.

With other numbers the result changes. These three questions still work.

Here the model is the cheap part and people are the expensive one. Cutting the review from two minutes to one is worth 8 hours a month. Switching to a model at half the price is worth 7 dollars. With millions of cases it can turn around. Which is the expensive part in yours?

Hours aren’t interchangeable. The 40 saved belong to the technicians, and the 16 spent are Miriam’s. The spreadsheet shows a positive balance. For her it’s new work. Who gains, and who puts in the hours?

The cost that grows most is the one you don’t see at the start. Google’s books use *toil* for manual, repetitive work that increases with the size of the service and leaves nothing better than before. If every new part means editing a list by hand, those 6 hours will turn into 12. Which part grows when use grows?

> **Good place to stop.** When you come back, try to say where the threshold’s 15 visits come from.

## The page for the worst day

A **runbook** is a written procedure for a specific situation: what’s happening, how to confirm it, what to do, how to know it worked and who to call if it didn’t. It’ll be read by someone who didn’t build the system, with the phone ringing.

That’s why the ones written by whoever knows most tend to fail: they skip what seems obvious to them. “Restart the service” doesn’t say which one, from where or with which account. Amazon recommends having another person test it by following it to the letter. That brings out the gaps you can’t see on your own.

There are two ideas about what to write. One wants to cover every failure. The other, only a few, always with the same first step: go back to what was working. For a small team we prefer the second. If the parts list didn’t come out, Miriam goes back to asking over the radio as she did before, and the investigation can wait until noon. A one-page procedure people understand beats a complete one nobody opens.

After a serious failure, someone writes down what happened and what’s going to change. At Google they do it **without looking for culprits**: they assume each person acted reasonably with what they knew. The reason is practical. If telling people about a mistake brings punishment, the next one won’t be told.

## Handing over

The **handover** is the step where the system becomes someone else’s. It gets confused with a meeting and a folder. When Google’s reliability teams agree to take on a service, they carry out a review first, train the people who’ll operate it and pass over the responsibilities gradually, with the team that made it still close by. At Osvaldo’s company there’s one person, not a team. The sequence can be copied all the same:

1. Renata operates and Iván watches.
2. Iván operates and Renata watches.
3. Iván operates alone for a week, with Renata available.
4. Renata loses her access.

The second step is the one that gets skipped when time is short, and it’s where the questions come up. The fourth protects them both: for as long as Renata holds the key, she’ll be the one responding. The guide from 18F, which was the US government’s digital team, gives another check you can use: have an outsider read the documentation and say whether it explains the code.

Along with the system go the things nobody mentions: who pays the model’s bill, when the keys expire, who to call at the software company, what was deliberately left undone. The exercise on logs, outages and cost has you write part of this for the delivery business’s assistant.

## What people still argue about

**Who should operate what an FDE built?** One position says whoever builds, operates, because that’s how you learn from failures. Another, that an FDE tied to operations at five customers can’t help the sixth. Both work if the handover has a date. What causes problems is a common situation: nobody decided, and whoever first picked up the phone is still answering it.

**How much security for a pilot?** Demanding a bank’s controls from a two-week trial kills it before it starts. Leaving it with none creates a habit that’s hard to break, because pilots people like tend to stay. One possible criterion: the formality can wait, the possible damage can’t. A pilot can do without a metrics dashboard. It can’t have an account that deletes visits.

## Further reading

- **“Prompt injection is not SQL injection (it may be worse)”**, NCSC, United Kingdom. Explains why the known solution doesn’t carry over. It’s written by someone from the organization, and has parts that are opinion, clearly marked.
- **“Canarying Releases”**, in *The Site Reliability Workbook*, Google. The principles always hold. The volumes are those of an enormous company, so redo the sum with yours.
- **“The Flaws of Policies Requiring Human Oversight of Government Algorithms”**, Ben Green, 2021. Uncomfortable for anyone who settles everything with “a person approves it.”
- **“Observability primer”**, OpenTelemetry. The concepts of metrics, logs and traces on one page, without selling a tool.
