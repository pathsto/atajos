---
original: a491a97e9e8e
---
**Fictional case.** A delivery business’s assistant works well. In release week, someone opens the logs and finds customers’ phone numbers and addresses. The release stops.

Which question on day one would have prevented the surprise?

## Four questions {ejemplo}

- What personal data does it touch and what ends up in the **logs**, the system’s records?
- What can it read and what can it change?
- Who approves before it sends, pays or deletes?
- What does the office see if the model doesn’t respond?

Take the answers to whoever reviews security while the design is still cheap to change.

## Limits live outside the model

**Least privilege** means granting only the permissions the task needs. If the assistant only reads orders, its account can’t delete them, even if the model makes a mistake or a message tries to steer it off course.

An instruction that says “don’t delete” guides. A permission that doesn’t exist prevents.

## Takeaway {llevarte}

==Design as if the model will fail at some point.== Decide now what harm it couldn’t cause and who would stop it.
