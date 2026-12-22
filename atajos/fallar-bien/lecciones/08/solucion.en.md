---
original: 83de6b95d7e3
---
## Closing report

The budget allows 5,000 × 0.002 = 10 failures. We had 3 + 8 + 2 = 13. We went over by **3 queries**. We got 4,987 out of 5,000 right, or 99.74%. We missed the internal target. The contract allows up to 15 failures before we fall below 99.7%, so the bill is the full **900 pesos**. The nine minutes of disruption belong in the timeline.

At closing time the logo change is frozen. The fix qualifies for the exception once verified. That evidence is still missing. E7 got one voucher W1 worth 25. The second send retrieved the result for H7. I’d check the ledger for a single issuance for E7 before marking it resolved.

R4 omitted Z and both importers accepted the same readable but incomplete catalog. Restoring R3 brought tracking back. The import team should require all mandatory zones before activating another version.

## Acceptance test

In two isolated copies running R3, look up known shipments in Z and one other zone. Record expected statuses. Submit R4 and require a rejection identifying Z. Both branches should still run R3 and both queries should keep returning the expected results. Then submit a complete R5 with a new label and verify the label and statuses at both branches.

Starting with an empty simulated issuer, lose the reply after issuance and retry with H7. Require one voucher worth 25 and matching IDs in the ledger and reply. If R4 goes live, a query fails or a duplicate appears, stop and restore the starting state. If R5 fails to go live, I’d still withhold approval. Blocking every import would also have rejected R4.
