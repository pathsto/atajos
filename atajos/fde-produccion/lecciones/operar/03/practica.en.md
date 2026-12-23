---
original: 722b39c8771a
---
The team at the fictional delivery business submits this note for the security review. The assistant reads orders and notices, and writes drafts that the office sends. The note sounds confident and contains **three errors**.

1. The log stores order number, time, duration and result. Only support can read it.
2. In a copy of the log we replaced each order number with a code, and we keep the table linking them elsewhere. That removes the personal data, so anyone can see it.
3. The assistant’s account reads orders and notices. It can’t change them or see what customers owe.
4. The office approves once, at the start of the shift, and that approval covers the morning’s messages.
5. The instructions forbid deleting orders. For that reason the assistant can use the maintenance account too.
6. If the model doesn’t respond within 10 seconds, the order appears with its latest notice and the time. The office writes the reply.
7. If the notice lookup fails, the screen says so and no draft appears. The office calls the driver.
8. The log and its copies are deleted after 30 days. Someone on the team checks every month that it happened.

Hand in the following:

- The three errors. For each, the specific harm it allows and the fix.
- A test for each fix, with the result you expect to see. Use test data, never a customer’s.
- If only one could be fixed before the meeting, which you’d choose and why. Then decide whether the assistant can go out with the other two pending.
- The “Permissions,” “Actions” and “Logs” rows of the [template](../../../plantillas/05-revision-de-seguridad.en.md), filled in for the delivery business. Write “Closed” only if a test has been done.
