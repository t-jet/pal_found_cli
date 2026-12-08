Subject: 2026-12-04 v14 host binding only
Created: 2026-12-04T22:03:39
Updated: 2026-12-04T22:03:39
---
## Developer handoff
- QA v14 old-stage annex preflight is `TESTEXEC-083` comment `20261204-215614-@qa-engineer`. The correction changes A01-A06/A08/A09 only; A09 now excludes the 31 Python examples and 12 guides from `resource_leaves` in that scoped preflight.
- The new nonexecuting gate is `.ept/tmp/rest089_host_v14_collect/qa_gate_v14.json` SHA-256 `cbd6bba10c18081602b20ab27977f8c3e1dedb9d4f4508b83c17bc9d5b1072e4`; flow manifest SHA-256 `0dfda8daafa85b462e153836147d971500f3f4742b0915d1210ccafc774d0adf`. Exact 90-file reader metadata SHA-256 `bad266712fb4b3dc4a903b10550d9805a08eb5d4d02050e5db41c177ac82927b` passed nonexecuting hash and lineage checks.
- Guarded collector, independent six-dimension A09 rereview, and QA retest remain pending. No defect closure or formal PASS claimed.
