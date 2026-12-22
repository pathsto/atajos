---
original: 5eee3dc4c8b3
---
# From a permission change to a visitor’s error

In its November 18, 2025 report, Cloudflare describes how a ClickHouse permission change affected its network. Read it as an on-call engineer by following the file one system wrote and another consumed. That explains how someone who never queried the database could get an error.

## What Cloudflare reported

1. A query looked up columns by table name without restricting the database. Expanded permissions made columns from another database visible too. Rows appeared twice in the result.
2. The query fed a feature file used to detect bots. Distribution carried the same problem to many servers. The faulty file contained more than 200 features, exceeding the module’s limit.
3. In FL2, the proxy that receives and routes requests, the error loading that data caused a program failure. Visitors saw HTTP 5xx errors. Cloudflare distinguishes this effect from what happened on the previous proxy version.
4. During the gradual rollout, good and bad files alternated depending on which machine answered the query. A brief recovery could vanish with the next file.

The company reports stopping generation and distribution, supplying a known good file and forcing a restart of its core proxy. Think through what a restart alone would have achieved while the faulty file was still arriving.

## Reproduce the mechanism with four rows

In this **fictional simulation**, the reader accepts files with up to three features, including files with exactly three. Each visible row produces one feature. Only database P belongs in the result.

| Database | Table | Column |
|---|---|---|
| P | T | a |
| P | T | b |
| Q | T | a |
| Q | T | b |

When only P was visible, looking up T returned two rows. With access to Q as well, the same query returns four. Filtering by P and T gives the expected two. The rows from Q may be perfectly valid in Q.

## Where to break the chain

Try an extra safeguard on paper. The reader keeps the last good version if a candidate exceeds three features and reports the rejection. Start with no active file. Feed it files of sizes 2, 4 and 3 in that order. Before reading on, write down the active size after each submission.

| Incoming features | Decision | Active features |
|---|---|---:|
| 2 | Accept the first file because it falls below the limit | 2 |
| 4 | Reject the file and keep the previous one | 2 |
| 3 | Accept the replacement because it meets the limit exactly | 3 |

The active sizes are **2, 2 and 3**. The final submission shows that the reader can resume updates after a rejection.

Is the size limit enough? Remove the last row from Q. Three features now pass and one still comes from the wrong database. The source filter and the limit address different failures. This test is a proposal for the exercise. The report alone doesn’t establish that Cloudflare adopted it.
