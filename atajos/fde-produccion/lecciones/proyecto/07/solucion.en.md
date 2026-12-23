---
original: 2bb32c37d47e
---
# The three mistakes

**Sentence 3.** Nobody measured the wait with the assistant. A ready draft doesn’t tell you how long the office takes to open it, or what happens with the 6 complaints that need a question or a phone call. *Correction:* “We didn’t measure the wait with the assistant. That would take a pilot.”

**Sentence 6.** The eval is 16 cases with a fake model. Not seeing a serious failure doesn’t show that one can’t happen. Besides, 5 of the 16 drafts were incomplete. *Correction:* “It had no serious failures in 16 cases. A person reads and approves every message.”

**Sentence 7.** 1.59 is the cost per **complaint**: 25.45 ÷ 16. Per order it’s 25.45 ÷ 60 = **0.42**. *Correction:* change the number or change what it’s divided by.

Sentence 1 says where the median comes from and how many complaints there were, so you can see one is missing. Sentence 2 talks about what was recorded and doesn’t promise it’s enough to answer. Sentence 5 tells you about the version that failed, with the reason. Sentence 8 is true, and it would help to add that the order number can lead to a person, so access is limited.

# One possible page

> **Replies to delivery complaints** · Practice project with fictional data and a fake model.
>
> **The problem.** In one week, the 15 complaints that got an answer waited a median of 85 minutes. One was never answered. In 10 of 16, the driver had already recorded what happened, in a system the office checks by hand.
>
> **What it does.** It joins the spreadsheet with the notices, marks each order as confirmed, inferred or unresolved, suggests a reply and waits for a person to approve it. You can import again without duplicating anything. If the model doesn’t answer, the office still sees the status.
>
> **What went wrong.** The new version of the replies went from 11 to 15 right out of 16 and told someone their order had arrived, with no notice at all. I didn’t use it. My own mistake was reading the app’s dates as day/month: there was no error, and the delivery without a number stopped finding its order.
>
> **What I’d do next.** Look at the status again right before sending, because a notice can come in after the approval. And measure the wait in a pilot.
>
> **Running it.** Python 3.11 or later, nothing to install: `python3 probar.py` and `python3 oficina.py --persona "Your name" --en`.

Yours works if every number can be produced again with a command, if “what went wrong” tells something specific and if someone who doesn’t know the project understands the problem from the first sentence.

# “Can we turn it on this Monday?”

One possible answer: “For the office to see each order’s status next to the complaint, we can start a trial in one area. Sending replies still needs work: the ones you saw were written by us, not by a model. First we have to choose one, run the 16 cases plus some new ones, and have one of you take charge of it.”

Yours works if it separates what works from what hasn’t been tested and says what’s missing, with someone in charge.
