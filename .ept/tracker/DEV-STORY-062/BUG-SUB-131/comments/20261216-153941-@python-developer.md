Subject: T05 root cause and narrow correction plan
Created: 2026-12-16T15:39:41
Updated: 2026-12-16T15:39:41
---
## Reproduction and root cause
At skills commit 868002730a81b5ab5f982b72c97e6ccd1470d674, `pipelines/testing.md` line 101 claims the build report identifies evaluated expectations, severity and outcome; its source list at line 117 cites Preview Transforms. Q202 Tech Lead review `20261216-114132-@tech-lead` found Preview Transforms covers sampled preview without a build. Thus T05.procedure.C05 lacks support. The defect is documentary; no application log applies and historical TESTEXEC-062 9/9 PASS remains unchanged.

## Expected and plan
Use the approved Q228 transient retrieval recipe for Palantir Define data expectations. QA and an independent reviewer must hash and inspect the same full response, record scoped support for Builds failure visibility and Job timeline Expectations results/breakdown, then discard raw bytes. If supported, replace only the line-101 claim with that concrete inspection path and add its source URL; keep preview wording and all other guide content. Rehash exact guide, check links/content and route independent QA/TL review. Keep T05.procedure.C05 PENDING until their verdict; no tenant result claimed.
