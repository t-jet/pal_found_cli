Subject: Correction: six accepted current asset deltas
Created: 2026-12-16T11:28:11
Updated: 2026-12-16T11:28:11
---
### Correction to 20261216-112727

That comment called all 24 changed guide rows accepted. It was wrong. erify_asset_deltas computes changes only for the historical formal accepted-ID set, which is 261. At a21a3be→ab459: all 425 register IDs remain; 24 guide rows changed, but only six intersect the 261 accepted set. Exact required current-delta IDs, sorted: 2.orchestration.Build.cancel (F075-10), Build.create (F075-11), Build.get (F075-12), Build.get_batch (F075-13), Build.jobs (F075-14), Build.search (F075-15). All are DEV-STORY-075.

The other 18 changed rows are outside this verifier's accepted set: 12 DEV-STORY-073 filesystem, four DEV-STORY-083 Attachment, two DEV-STORY-091 Widget. They remain pending their own domain QA; their guide changes cannot claim current-delta acceptance.

F075-12 has source, technical, semantic and approval receipts plus one row at f25c64c. F075-10 has technical receipt only; F075-11,13,14,15 lack complete receipt sets. Thus root manifest requires exactly six Build rows on this candidate, not 24. Existing verifier rejects one-row root manifest. No formal credit or code mutation. The prior 24-row completion recommendation is superseded.
