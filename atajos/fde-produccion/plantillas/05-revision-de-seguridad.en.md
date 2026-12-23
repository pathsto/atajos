---
original: 7bd27cff86a0
---
# Security review checklist

**When:** the stage of handing over and running. Start it when you request access and close it before going out.
**Don’t use it** to replace the customer’s security reviewer or to declare that something complies with a law: it helps you arrive prepared for that conversation.

Start it on day one. “Test” is for something you did, with its result. “It’s secure” doesn’t count. If a topic doesn’t apply, write why.

```markdown
# Security review · <system> · <date> · Reviewer: <name>

| Topic | Question | Our answer | Test and result | Status |
|---|---|---|---|---|
| Data | What personal data does it use and what’s unnecessary? | | | |
| Providers | Which companies receive it, and how long do they keep it? | | | |
| Permissions | Who can log in, and what can each account read, change or send? | | | |
| Outside text | What harm could it do if it takes text it reads as an order? | | | |
| Actions | What needs a person’s approval? | | | |
| Logs | What’s stored, who sees it, when is it deleted? | | | |
| Failures | What do people see when something doesn’t respond? | | | |
| Exit | How is it switched off and who removes access? | | | |

It can go out if: <which rows must be closed>
Pending: <what, who, by when>
```

## Complete example

Fictional case: an appliance repair workshop has a screen with the status of each repair. The system prepares a message and Tomás, at the counter, approves it. Nora keeps the spreadsheets. The questions are the ones in the template.

**Security review · Repair status · Wednesday, March 10, 2027 · Reviewer: Nora**

| Topic | Our answer | Test and result | Status |
|---|---|---|---|
| Data | The model gets the note and the repair number. The program adds the phone number at the end | We checked 10 requests to the model: none contained a phone number | Closed |
| Providers | The note goes to the model’s service | We still have to read how long it’s kept | **Pending** |
| Permissions | Tomás and Nora log in, each with their own user. Spreadsheet, read only | We tried to get in without a user and to change a test row: both rejected | Closed |
| Outside text | A misread note could propose the wrong status. It can’t send anything | An unapproved draft didn’t go out | Closed |
| Actions | Tomás approves every message. If the text changes, he approves again | We changed an approved draft: it asked for approval again | Closed |
| Logs | Repair number, time, status and who approved. 30 days | We searched for a test phone number: it wasn’t there | Closed |
| Failures | The original note is shown with its time, and no draft | We cut the connection to the model: the note stayed visible | Closed |
| Exit | Nora removes the read account and stops sending | She did it once, in 3 minutes | Closed |

**It can go out if:** all eight rows are closed.

**Pending:** Nora reads the service’s terms before Monday the 15th.

*Sources: the topics of permissions, approvals and logs follow OWASP recommendations in [Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) and the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), both CC BY-SA 4.0.*
