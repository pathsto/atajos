---
original: db55e0c128fb
---
A fictional museum imports prices for venue A. The generator selects all visible rows from table T. After a change it sees these rows in order.

| Venue | Table | Category | Price |
|---|---|---|---:|
| A | T | General | 20 |
| A | T | Child | 8 |
| B | T | General | 30 |

The reader accepts up to three rows. For repeated categories the last row wins. The previous version contained only the first two rows. Four general admission tickets sold under the new version.

Work out the financial impact compared with A’s prices, decide how to restore correct pricing and design a test that would catch a recurrence.
