---
original: 77c4d40fa104
---
**Item 2.** Replacing the order number with a code lowers the risk, but the table leads back to the order and, from there, to the person. The European data protection regulation puts it this way: pseudonymised data that can be attributed to someone using additional information is still personal data. That regulation may not apply to this business, but the reasoning holds. *Fix:* drop the code if nobody uses it, or protect the copy like the original log. *Test:* sign in with an account outside support. I expect a rejection.

**Item 4.** Nobody reads messages approved in advance. A false “your order was delivered” would go out unseen. *Fix:* approve every draft, and again if it changes. *Test:* prepare two drafts and approve one. I expect only that one to go out.

**Item 5.** The instruction guides the model. It doesn’t take the permission away from the account. A model error could delete orders. *Fix:* use only the read account from item 3. *Test:* check which accounts the assistant can use and, from its own environment, try to sign in with the maintenance one. I expect to find only the read account and to have the sign-in rejected. Then try to delete a test order and see that it’s still there.

**Why the similar items are fine.** Item 1 can lead to a person through the order too, which is why it limits who reads it. Item 3 describes permissions, not instructions. Item 6 shows data with its time and item 7 says it’s missing: neither presents something as current when it isn’t.

**Which one first.** I’d choose 5, because deleted orders can be hard to restore and the fix is to remove an access. You can also defend 4, which affects customers every day.

**Can it go out with two pending?** No. With 4 open, messages go out unreviewed, and with 2 anyone can see records that can still be linked to customers. An alternative is to go out without the copy of the log, closing access today, and with approval per message. That amounts to fixing them.

**The three rows.** One possible version:

| Topic | Our answer | Test and result | Status |
|---|---|---|---|
| Permissions | One account that reads orders and notices. The maintenance one, removed | We still have to try signing in with the maintenance one | Pending |
| Actions | The office approves every draft, and again if it changes | We still have to try two drafts and a single approval | Pending |
| Logs | Order number, time, duration and result. Support reads it and it’s deleted after 30 days, along with its copies | We still have to try opening the copy with an account outside support | Pending |

All three stay pending because the exercise describes tests nobody has run yet. If you wrote “Closed,” check which result backs it up.
