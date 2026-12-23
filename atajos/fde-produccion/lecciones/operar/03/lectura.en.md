---
original: 84ce8bc7d63a
---
# “Use my account and we’ll start today”

- **What you need:** to have seen how the office approves and what the log keeps.
- **What you’ll have done:** three errors found in a security note, each with its fix and its test.
- **Time:** about 50 minutes. That’s an estimate we haven’t measured yet.

The manager of the fictional delivery business wants the assistant to start today and offers you his own account. It can read orders and delete them too. Do you take it?

## The account it signs in with

The assistant needs to read two things: orders and notices. Ask for an account that can do only that. This is **least privilege**: if the task can be done without a permission, the account doesn’t have it. It doesn’t write to the spreadsheet, see debts or send messages.

With the manager’s account, a mistake by the model could delete an order. An instruction that says “don’t delete” guides. A permission that doesn’t exist prevents.

OWASP, a foundation that publishes security guides, describes the risk of giving a model-based system more functions, permissions or autonomy than it needs.

## If it goes along with someone else’s text

What if a customer writes something the model takes as an instruction? Marking that text as external content helps, but OWASP says it’s unclear whether a foolproof method exists. So the useful question is what would happen if the model went along with it. At the delivery business, the worst outcome is an odd draft, and whoever reads it throws it out.

## If it’s the data that’s missing

In the lesson on logs and outages, the model stopped answering. The status and the time stayed, and the office wrote the reply. If the notice lookup fails it’s different, because the data is missing. The screen says so and the office calls the driver. Showing the last status without its time would pass off old data as current.

## A test someone else can repeat

Show the security reviewer the path of one complaint and, at each place where something gets stopped, a test they can repeat. “From the assistant, we tried to change a test order and the system rejected it” is more useful than “access is secure.”

The [security review checklist](../../../plantillas/05-revision-de-seguridad.en.md) has a column for that. In the practice you’ll fill in three rows.
