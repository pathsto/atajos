---
original: 7460d704e42d
---
A fictional workshop issues vouchers using a simulator. Each valid new request creates a voucher. While a key is stored, repeating it with the same data returns the previous voucher and changing the data causes a rejection. Each request finishes before the next begins.

| Turn | Order | Key | Value | Record |
|---|---|---|---:|---|
| 1 | X | J1 | 15 | V1 issued and reply lost |
| 2 | X | J1 | 15 | Reaches simulator |
| 3 | Y | J2 | 15 | Reaches simulator |
| 4 | Y | J2 | 18 | Reaches simulator |

The keys remain stored through turn 4. The following day the team confirms that J1 has been deleted. The workshop still lists X as pending.

Reconstruct the vouchers and their total value. Decide what to do about X and calculate the effect of resubmitting it without investigating.
