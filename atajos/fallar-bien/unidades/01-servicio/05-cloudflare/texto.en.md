---
original: 18462ac18f76
---
On 18 November 2025, a database permissions change affected web traffic passing through Cloudflare. What connected those permissions to the pages people were trying to open?

Read this reconstruction from the company’s public report. Look for a point where someone could have broken the chain.

## Follow the file {ejemplo}

A ClickHouse query looked up column information without filtering by database. Wider permissions exposed columns from multiple databases. Duplicate rows appeared in the results.

Those results fed a file of features used to detect bots. The file travelled across the network carrying more features than the module could handle. In FL2, the proxy that receives and routes requests, the error caused the software to panic. Visitors saw server errors.

## Recovery and prevention

Cloudflare reports that it stopped generating and distributing the file, sent out a file known to work and restarted the proxy.

Now try a thought experiment. If the distributor rejected files over the limit and kept the previous version, which link would that break? This is a proposal to evaluate. The report alone can’t tell us whether our proposed check is in place.

## Takeaway {llevarte}

==Trace the data from the initial change to the visible harm.== Separate what the company reports doing from what you’d like to test.
