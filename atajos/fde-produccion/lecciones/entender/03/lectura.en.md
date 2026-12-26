---
original: 5aa8baa03d05
---
# Renata isn’t building anything yet

This reading is about what happens before building: understanding what the customer needs, measuring it, deciding what’s in and finding out where you might be wrong. By the end you’ll be able to explain why each of those saves work, and when it isn’t enough.

**Time:** about 18 minutes of reading. The six questions take another 10 to 15. These are estimates, not timed. Two places are marked as good points to stop. If you can’t answer a question, go back to the section, close it and try again before looking at the answer.

**Fictional case.** We’re following Renata, the FDE that a scheduling software company sent to work with a customer that maintains refrigerators for shops. Osvaldo, the operations manager, asked for “an AI that optimizes the routes.” Every number in the case is made up, and you can redo the sums with what’s written here.

## A request is a hypothesis

When someone asks for “an AI that optimizes the routes,” one sentence brings three things stuck together: something that bothers them, an explanation of why it happens and a solution. Osvaldo sees that the technicians can’t get to everything. He supposes it’s because they drive too much. From there it follows that the routes need better ordering.

What bothers them is almost always real. The explanation may be wrong, and the solution depends on it. That’s why it helps to treat the request as a **hypothesis**: an idea you can test before you invest in it.

GOV.UK, the British government’s digital service guide, calls the phase where this happens **discovery**. If a team is handed a solution that’s already defined, the guide asks it to rewrite it as a problem to be solved. And it makes a point that’s quickly forgotten: ending discovery with a decision not to continue is a good result, because it avoids spending on something that wasn’t needed.

That guide is written for public services with full teams, and it reckons on four to eight weeks. An FDE usually has days. The time shrinks and the reasoning stays the same.

**Why doesn’t the customer just tell you the problem?** There are respectable reasons. They’ve thought about it and are bringing you their conclusion to save you the trip. They saw a similar solution somewhere. They had to give it a name to get a budget. If you answer “that’s not your problem,” you’re telling them they wasted their time. It works better to ask about the path: “What did you see that made you think of the routes?”

Shape Up, the book where the company Basecamp explains how it decides what to build, has a similar example. People were asking for a calendar. Instead of asking a customer what she wanted it to look like, they asked **when** she had wanted one. The answer was a specific situation, a good deal smaller than a whole calendar. “When” leads to a fact; “what would you like” leads to imagining a screen.

There’s an opposing view worth hearing. Sometimes the customer knows very well what they need, and discovery becomes a polite way of not believing them. If Iván, who runs the systems, asks for an export in another format because the accounting system can’t read the current one, the problem is already demonstrated: seeing the error once is enough. **How much to investigate depends on what it costs to be wrong**, and a bad export gets fixed in an afternoon.

## Watching, listening and measuring give you different things

Renata has three ways of finding out how the work gets done. They fail differently, which is why they’re useful together.

**Asking** gives you the reasons, the history and what worries people. It fails because people describe how the work should be, or how the worst day went. Nobody’s lying: we remember what stands out.

**Observing** shows what nobody mentions because it seems obvious to them. Miriam, the coordinator, asks a technician over the radio which parts he’s carrying. She never brought it up in the meeting. It fails because you see only a few hours, and because people work differently when they’re being watched.

**Looking at the records** gives you quantity. It fails when the record doesn’t keep what matters, or when one name means different things. “Closed,” in this customer’s schedule, can mean the refrigerator is running or that the technician left.

Vinoo Ganesh, who also passed through Palantir, tells a story from his own work that shows the value of being there. At a customer of a startup he later worked for, one data quality person kept blocking a move to a faster file format, and nobody understood why. They sat down to watch her: she checked files by double-clicking them, and the new format didn’t open that way. They built her a viewer that night, and two days later she approved the change. The process went from 17 hours to 2. It’s Ganesh telling his own story, so take it as a good example and not as proof that it always goes like that.

When she’s done, Renata sorts her notes into three groups: what she saw, what she measured and what she was told. It’s the same separation you made with the morning in the delivery business’s office.

## Measure before you promise

The **baseline** is the measurement of how things are before you change something. Without it, three months from now everyone will remember whichever past suits them.

Renata asks Iván for a month of history. It’s 20 working days and 480 repair requests. In 96 of them someone had to go back a second time. That’s 20%, and 576 visits altogether. Osvaldo didn’t know the number. Miriam said it sounded low.

With the history and two afternoons of going through notes, she sorts out why they went back:

| Reason for the second visit | Requests |
|---|---|
| A part was missing | 54 |
| The diagnosis changed once the unit was opened | 24 |
| The shop was closed | 12 |
| Unknown | 6 |
| **Total** | **96** |

Now she can compare Osvaldo’s idea with another one. She does a rough sum, with two assumptions she writes down: each visit takes 25 minutes of travel, and each second visit takes 90 minutes in all.

- **Better routes.** That’s 576 visits at 25 minutes: 240 hours of travel a month. If the routes improved by 10%, that would save 24 hours.
- **Fewer returns for parts.** That’s 54 visits at 90 minutes: 81 hours. If half were avoided, that would save 40 and a half hours.

The sum doesn’t prove the routes are fine. It says that, under these assumptions, something else pays off more, and it shows what you’d have to believe to think otherwise: that the routes can improve by 17% or more. If Osvaldo has reasons to believe that, the discussion becomes about that number, which can be found out.

Look at the 6 requests with an unknown reason. Renata leaves them in the table. Spreading them across the other reasons would make a tidier table and hide the fact that the records have a hole in them.

> **Good place to stop.** Before you come back, try to reconstruct where the 24 hours and the 40 and a half come from. If you’re missing a figure, look for it above. If you program, you can do “Look at the data and write down the number” now and come back.

## When they ask you to promise a number

Osvaldo looks at the table and asks what anyone would ask: “So how much will it go down?” There are three possible answers, and two are bad.

“By half” is bad because it comes from the sum above, where half was an assumption for the sake of comparison. By the next meeting it’ll be a promise.

“There’s no way to know” is bad because it’s true and doesn’t help anyone decide. Osvaldo has to justify an expense.

The third separates what depends on Renata from what doesn’t. She can commit to having the list there every morning before seven, to every suggestion saying what it’s based on, and to measuring the result the same way as the baseline. For second visits to fall, the storeroom also has to have the part, the technician has to load it and the request has to describe the fault well. About that she can state a condition: “With fewer than 15 visits avoided a month, the system doesn’t pay for its own upkeep, and I’d recommend stopping.”

That 15 isn’t a forecast. It’s a **decision threshold**: the point from which it’s worth going on. You can calculate it without knowing the future, because it depends on costs you already know. In the reading on delivering and operating you’ll see where it comes from. Agreeing on it before starting protects them both, because later on everyone gets attached to what they built.

Osvaldo may turn it down: “If I write that we stop below 15, the owner won’t sign.” Erasing the threshold to get the project approved isn’t a good idea. Renata can ask him which result would seem too low to him, or suggest that on that date they review it instead of stopping, with the cost in view. If he won’t agree to look at the result on a date either, that’s information too: someone has to decide whether to start anyway, and whoever decides has to know there’s no criterion for stopping.

The style depends on the customer. Some would rather hear a number and have it corrected later. If you get one of those, give the number with its conditions in the same sentence, and in writing. Conditions stated separately get lost the first time someone forwards the message.

## A number you can hit by cheating

Renata and Osvaldo agree that the pilot will track how many requests need a second visit. It’s a good measure. It can also be improved without fixing a single refrigerator.

A technician could close the request and open a new one for the second visit. Another could set out with a van holding every part in the storeroom. In both cases the number goes down.

This is known as **Goodhart’s law**: when a measure becomes a target, it stops being a good measure. David Manheim and Scott Garrabrant separate several ways it happens. Two are useful to us. In one, people change what they do in order to move the number. In the other nobody cheats: the measure went along with the result under normal conditions and, when you push it hard, the two come apart.

The usual answer is to add **guardrail metrics**, which show whether the target is being met at the expense of something else. For this case:

- new requests for the same shop and unit within seven days, which expose the second visit in disguise;
- parts that go out and come back unused, which expose the overloaded van.

Guardrail metrics have a cost too. Each one has to be calculated, and somebody has to look at it. Two or three are enough for a pilot. If you need ten, maybe the target was badly chosen.

There’s another trap, and nobody sets it: the calendar. In summer, refrigerators fail more. If Renata measures in the hot months and compares with the cold ones, she could end up celebrating an improvement that the weather brought. A **before and after** is more believable when there’s something to compare it with over the same dates: another area that isn’t using the tool yet, or the same months last year. If there’s neither, you report the change and say you don’t know how much of it is down to the tool.

## Scope: deciding what stays out

The **scope** is the agreement about what will be done, what won’t, and under which conditions. Many people think of it as a task list. It’s more useful as a decision about which risk to take first.

There are two ways to put it together:

- **Estimate.** You define what has to be done and work out how long it takes. The work sets the time.
- **Set a limit.** You decide how much time the problem deserves and look for a version that fits. The time sets the work. Shape Up calls this the *appetite*.

The book defends the second with a case of its own. A customer was asking for more complex permission rules, about six weeks of work. Asking questions brought out what had happened: someone had archived a file without knowing it would disappear for everybody. A warning solved it in a day. If you start from how much it deserves, you have reasons to keep asking; if you only estimate, you work out the six weeks.

The limit has its weak spot. Basecamp decides about its own product, and if something falls short nobody files a complaint. With a customer there are parts that don’t shrink: permissions, personal data, Iván’s agreement to touch the system. **We suggest** using both. First, list what can’t be cut and estimate it. With the time that’s left, decide which version fits.

In our case, the limit is six weeks. What can’t be cut: an account that can only read the schedule and add notes to it, without changing or deleting visits; no one outside the company seeing shop names; and a way of turning everything off. That takes two weeks. The other four have room for a daily list: for each of tomorrow’s visits, which part to load and what that’s based on. Assigning visits, touching routes and placing orders with the storeroom all stay out.

Writing down what stays out is uncomfortable, because it looks as if you’re covering yourself. It mostly helps the customer: Osvaldo finds out today, and not in week six, that the routes won’t be touched. The lesson “Agreeing on the scope” uses a two-sided sheet for writing it.

**Should you defend the scope?** The sources clash. Ted Mabrey, of Palantir, writes that an FDE wants the scope to grow, because that’s how you reach the important problems. With a fixed date and budget, the logic is the opposite. Both can be reasonable depending on who pays for the change, and that’s usually in the contract: charging by the hour, a fixed sum or as part of the license aren’t the same. Read it before you argue. If the FDE’s company is betting on a long relationship and absorbs the cost, growing can be the strategy. If there’s a fixed date and a fixed budget, growing without taking anything out means promising the same thing with less time. What never works is for it to grow without anyone having decided that.

> **Good place to stop.** When you come back, try to say which version you’d shrink to if the six weeks were four, and which part couldn’t be touched.

## Four people, four problems

A request comes in through one person and affects several. They’re called **stakeholders**: the people who decide on, use, maintain or put up with what gets built.

- **Osvaldo** wants more visits a day. He has to show the owner something in March.
- **Miriam** wants people to stop calling her. She’s afraid the parts list is the first step toward replacing her.
- **Iván** doesn’t want to be left with another system that breaks on a Saturday.
- **Pilar**, from administration, wants the parts used to match the parts invoiced.

None of them is wrong, and the system can’t put them all first.

A classic tool is to place each person according to their influence and their interest. The methods guide from 18F, the technology team the US government used to have, explains it that way and adds a warning: that map can expose people. A sheet that says “Miriam: low influence, against” is disrespectful, and a problem if it gets around. Write it as if she were going to read it.

The map also gets something important wrong. Influence over whether something is **approved** and influence over whether it’s **used** are different. Osvaldo can approve the tool in one meeting. Miriam can let it die without saying a word, just by carrying on as always.

When requests collide, it helps to look for what each person needs underneath what they ask for. Osvaldo asks for speed and needs something to show in March. Miriam asks not to be replaced and needs to go on deciding. A list that suggests and lets Miriam choose works for both. It does nothing for Pilar, and she has to be told so.

Sometimes no version reconciles them. Then the person who answers for the result decides, not whoever wins the argument with the FDE. Renata’s job is for that person to choose while seeing what each one loses. If Renata settles it on her own to avoid an awkward meeting, she’s left holding a decision that isn’t hers.

## Assumptions and risks: start with what could sink everything

An **assumption** is something you take as true without having checked. A **risk** is something that could go wrong. They’re connected: behind every important assumption is a risk that shows up if it turns out to be false.

Marty Cagan sorts a product’s risks into four questions: whether anyone will care, whether they’ll be able to use it, whether it can be built and whether it suits the business. Working at a customer’s adds a fifth, which is ours: whether they’ll let you. Qureshi, who worked at Palantir for eight years, says there were entire pilots, eight to twelve weeks long, that went on getting access to the data. The problem wasn’t technical. Somebody had to authorize it and wouldn’t or couldn’t.

GOV.UK advises using the phase after discovery, which it calls alpha, to test the riskiest assumptions first. It sounds obvious and it goes against habit. The natural thing is to start with what you know how to do, because it gets quick results and calms everyone down.

Renata writes hers down with the cheapest test for each:

| Assumption | If it’s false | Cheapest test |
|---|---|---|
| The request has enough information to guess the part | There’s nothing to build | Have an experienced technician try with 30 old requests, without seeing the answer |
| Technicians will load what the list says | You build something nobody uses | A list made by hand for three days |
| The storeroom has the common parts | The list is right and the van leaves empty | Count the stock of the ten most used |
| Iván can give an account that reads the schedule and adds notes | There’s no data, or nowhere to show the list | Ask for it on the first day |

The first test doesn’t use a computer. If a person who knows the trade can’t guess the part from what the request says, there’s little reason to expect a model to. Neither does the second: if the technicians don’t change what they load when given a handmade list, the list isn’t the problem.

A test is useful when, before running it, you wrote down which result would change your mind. Renata notes: “if the technician gets fewer than 12 out of 30, we don’t go on this way.” The 12 is her decision, open to argument, and it’s made before looking. If she chose it afterwards, she’d always find a way for it to come out well.

## Where all this fails

The method has limits, and it’s better to know them.

**Measuring leads you to prefer what gets measured.** The travel hours are in the system. How tired Miriam is, isn’t. A comparison in hours leaves her out without saying so. What can’t be counted still gets written down, in words.

**Discovery never ends if nobody ends it.** There’s always one more interview. A rule we suggest: stop when a new answer would no longer change what you’ll build first.

**Being close to the customer also skews your view.** After a month beside Miriam, Renata sees the world the way Miriam does. Adam Judelson, who also passed through Palantir, recommends doing the user’s job yourself for a while, and argues that this phase is a tool, not a permanent state. You have to go back to looking from outside.

**Sometimes the request was right.** The routes could turn out to be the problem. If that’s what the measuring shows, the discovery wasn’t wasted: now there’s a number for knowing whether the solution works.

Two sentences sum up the result of these weeks. Renata’s say: “Out of every 100 requests, 20 need another visit, and in more than half of those a part was missing. For six weeks we’ll try whether a list of suggested parts reduces them, without changing routes or who assigns visits.” The first sentence is the problem, and it would still be true if nobody built anything. The second is the bet, with its deadline and its limit. In the optional lesson about the empty courts you’ll write the two separately, for another request and with no help.

## Further reading

- **“How the discovery phase works”**, GOV.UK Service Manual. Short and concrete. Look especially at when it’s better not to continue.
- **“Set Boundaries”**, in *Shape Up*, by Ryan Singer. The chapter with the time limit and the calendar request. It’s written for a product company, so ask yourself what changes with a customer in front of you.
- **“Categorizing Variants of Goodhart’s Law”**, David Manheim and Scott Garrabrant, 2018. A brief article on the ways a number stops being useful.
- **“The Pitfalls of Project Status Reporting”**, Mark Keil and others, 2014. It’s about reports that hide problems. The reading on working with the customer comes back to it.
