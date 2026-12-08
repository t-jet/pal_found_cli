Subject: 2026-12-04 isolated scorer candidate and regression evidence
Created: 2026-12-04T16:27:47
Updated: 2026-12-04T16:27:47
---
## Root cause and correction
The public prompt asks for an exact local heading. The old scorer compared that short title directly with private path#heading candidates, rejecting valid page headings before semantic review. Candidate .ept/tmp/rest089_bug083_heading_v1/ checks each title against its case-specific, SHA-256-bound contract page. It rejects missing or duplicate H2 titles, unsafe paths, unbound or wrong-page evidence and fabricated support quotes. ggregate_v1.py reuses the reviewed collector's preflight, observation bindings and probe checks. A PASS requires an independent reviewer to bind the frozen answer, page hash, exact heading, section quote and semantic basis. No semantic verdict is inferred from heading presence.
## Exact candidate hashes
- heading_scorer_v1.py: SHA-256 0dbeca3b69612be349400185324cda4cb9b4a9b78009ca468fee92c214e6d36
- ggregate_v1.py: SHA-256 7d4e8bd53b26492c6c5089a72a6746eb9aa313d118307b77909a245a55990cf2
- controls_v1.py: SHA-256 62e598d88d561ee74c2a74d96fe22f818d1cf370ad41c8555da692671cec5de
## Bound source and regression
Rubric SHA-256 85fe139cd8ece7a51b83e973cfac9f536d80dad1d92f6c736b8141937f858c9; public prompt cea27744d2c9000ba16622f58443ef03da7859b26d192bec9ffb5e8cc03f6c0d; v6 metadata 6296c8888ac2365e886c1a79a8e151900991b8ac4dde3d7e4b727ba65a4a9ef; QA gate d4d4d73ffadc42fb8b51355402aeb24646f44b234d36aec53b7f02b09ee47c10; old collector unchanged at a0fe38aa5d7d5d7e4a20044e7623ba18d7cf7b58b444f33142a78fe64f3f3d1. python -B .ept/tmp/rest089_bug083_heading_v1/controls_v1.py exit 0: 239/240 native dimensions PENDING_REVIEW and OP23 prerequisite citation FAIL; positive reviewed-heading control; wrong page, absent or ambiguous heading, traversal, fabricated citation or quote, and invalid OP23 PASS all rejected. Versioned aggregate integration: 49 cases, 293 PENDING and one OP23 FAIL with empty synthetic review; one explicitly reviewed OP01 dimension can PASS while ormal_acceptance stays false. These are synthetic controls, not QA sign-off.
## Security and handoff
OWASP Top 10 self-review: reader and review paths are canonicalized and checked against manifest hashes; scorer performs no network request or mutation of frozen evidence; no credentials or user data added. No tracked product file changed. Independent Tech Lead review and QA semantic scoring still required; OP23 needs public-only reader correction before any full native PASS.
