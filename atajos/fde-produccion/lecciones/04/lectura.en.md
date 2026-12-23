---
original: 468633c2d231
---
# Six jugs that were really five

The office at the fictional delivery business wants to know what happened to each order. The records are in two places: a spreadsheet and an app that reports by **webhook**: as soon as someone marks a delivery, the app sends a message to the office’s system on its own. The person who keeps the spreadsheet confirms that it uses day/month/year and that each real order has its own number. The person who runs the app confirms that it uses month/day/year.

**Orders, office spreadsheet**

| Order | Customer | Date | Jugs |
|---|---|---|---:|
| P-101 | C-07 | 05/03/2026 | 2 |
| P-102 | C-12 | 05/03/2026 | 1 |
| P-103 | C-07 | 06/03/2026 | 2 |
| P-102 | C-12 | 05/03/2026 | 1 |

**App notices, in order of arrival**

| Event | Order | Customer | Date | Status |
|---|---|---|---|---|
| E-1 | P-101 | C-07 | 03/05/2026 | Delivered |
| E-2 | P-102 | C-12 | 03/05/2026 | Nobody home |
| E-2 | P-102 | C-12 | 03/05/2026 | Nobody home |
| E-3 | (empty) | C-07 | 03/06/2026 | Delivered |

Try joining them on paper before you read on.

## Step by step

**Dates.** 05/03 in the spreadsheet and 03/05 in the app are both 2026-03-05. The values alone can’t tell you, because both numbers are below 13. Confirmation from the people who enter the data settled it.

**Repeated row.** P-102 appears twice with everything identical. Since each real order has its own number, one stays. The jugs ordered are 2 + 1 + 2 = **5**, not 6.

**Repeated notice.** E-2 arrived twice. It’s the same event, so you process it once. Stripe’s documentation warns that the same event can arrive more than once and suggests logging the IDs you’ve already processed.

**Missing identifier.** E-3 doesn’t say which order it is. Customer C-07 has two, but only P-103 is dated March 6. The match is reasonable and gets marked as inferred. The office may have forgotten to enter another order, and the data can’t rule that out.

| Order | Date | Jugs | Status | Backing |
|---|---|---:|---|---|
| P-101 | 2026-03-05 | 2 | Delivered | Confirmed, E-1 |
| P-102 | 2026-03-05 | 1 | Nobody home | Confirmed, E-2 |
| P-103 | 2026-03-06 | 2 | Delivered | Inferred, E-3 |

## When two similar rows are different

Suppose E-4 arrives later: P-102, delivered, in the afternoon. It has a different event number. It isn’t a copy of E-2: the driver went back and found someone home. Both things happened, and the current status is the latest one.

To decide which is latest, look at when it happened, not the order of arrival. Stripe doesn’t guarantee that events arrive in the order they were generated either. If two times are tied or one is missing, check the source system.
