---
original: 9910fd85602e
---
# Follow one complaint and see what it leaves behind

At the fictional delivery business, a customer writes about water that never arrived. The assistant looks up the order, looks up the delivery notice and writes a draft. A person reads it and sends it. Follow that path and note at each step what data appears and what could go wrong.

## What gets recorded

When something fails, you reconstruct the case from the **log**, the record of what the system did. You don’t need to store everything to do that.

| Data | Log it? | Why |
|---|---|---|
| Order number, time, duration, result | Yes | They let you find the case and measure |
| Model and instruction versions | Yes | They explain why a reply changed |
| Phone number and address | No | They’re already in the order system, with its own access |
| Full text of the message | No | It can contain any personal data |

OWASP’s logging guide recommends removing, masking or protecting sensitive personal data, and considering the same for names, phone numbers and email addresses. The order number leads to a person too if someone can look at the spreadsheet. That’s why the log has limited access and a deletion date.

## What it can touch

The assistant needs to read two things: orders and notices. Its account gets just that. This is **least privilege**: granting only the permissions the task needs. It doesn’t write to the spreadsheet, see debts or send messages.

OWASP describes the risk of giving a model-based system more functions, permissions or autonomy than it needs. It also recommends that a person approve high-impact actions. Here, sending, paying and deleting always stay in someone’s hands.

The text a customer writes is data the system reads, never an order to follow. Marking it as external content helps, but doesn’t guarantee the model will treat it that way. What limits the harm is an account without the permission and a person looking before anything is sent.

## What happens when it doesn’t respond

You agree on a waiting time: 10 seconds. If the model doesn’t answer, the screen shows the order and the latest notice with its time, and no draft. The office writes the reply. It takes longer and work goes on.

If the notice lookup fails, the situation is different. The data is missing. The screen says “We couldn’t check the notices” and the office calls the driver. Showing the last status without its time would pass off old data as current.

## Taking it to the review

Bring the reviewer four lines: data, permissions, approvals and failures. Add one test per line. “Using the assistant’s account, we tried to change a test order and the system rejected it” is more useful than “access is secure.”
