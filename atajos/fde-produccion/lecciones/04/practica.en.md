---
original: bd41dd074001
---
Another week at the same fictional business. The spreadsheet uses day/month/year. The app uses month/day/year and a 24-hour clock. Each real order has its own number and, if a number repeats with everything identical, it’s the same row entered twice.

**Orders**

| Order | Customer | Date | Jugs |
|---|---|---|---:|
| P-201 | C-03 | 08/04/2026 | 3 |
| P-202 | C-15 | 08/04/2026 | 1 |
| P-203 | C-15 | 08/04/2026 | 2 |
| P-204 | C-21 | 09/04/2026 | 4 |
| P-201 | C-03 | 08/04/2026 | 3 |
| P-205 | C-30 | 09/04/2026 | 2 |

**Notices, in order of arrival**

| Event | Order | Customer | Date and time it happened | Status |
|---|---|---|---|---|
| W-1 | P-201 | C-03 | 04/08/2026 10:10 | Delivered |
| W-2 | (empty) | C-15 | 04/08/2026 11:00 | Delivered |
| W-4 | P-204 | C-21 | 04/09/2026 15:30 | Delivered |
| W-3 | P-204 | C-21 | 04/09/2026 09:20 | Nobody home |
| W-1 | P-201 | C-03 | 04/08/2026 10:10 | Delivered |

Each delivery notice covers exactly one complete order.

1. Build one row per order with the date as year-month-day, jugs, status and backing: confirmed, inferred or unresolved.
2. Work out how many jugs were ordered, and the minimum and maximum delivered according to the notices.
3. C-15 and C-30 complain. Write what you can tell each of them today and what you’d find out first.
