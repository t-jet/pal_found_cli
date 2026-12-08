Subject: Root cause and scoped adoption plan
Created: 2026-11-30T16:18:08
Updated: 2026-11-30T16:18:08
---
## Root cause and fix plan
- Reproduced at integrated skills commit `a5a5d4bd0f990095e5b8aad639cd9590e1d13e26`: `git ls-tree` has no `tests/test_ontology_decision_examples.py`. Reviewed Ontology commit `a5fa6f58efc7bf9d69f08ca70c8f185432331e2e` contains blob `cf2d096b144af26be3b230368f9f9d8957cb444e` (SHA-256 `D3DF691B51ED93757E5014A4A768CC2BD685E30C91402B14CE5D46605F1403F5`). The exact content diff across owned leaves, fixtures, overview and test is one deleted test.
- Root cause: integration omitted reviewed test while retaining its guide and fixture bytes. No Ontology implementation change is needed.
- Plan: restore reviewed test byte-for-byte on isolated branch from `a5a5d4b`; run 13 focused cases, targeted regression and lint; prove sole tracked change and request independent review. QUESTION-203 continues to block formal reader testing.
