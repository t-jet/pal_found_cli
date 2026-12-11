Subject: Reproduction, root cause, and fix plan
Created: 2026-12-11T17:38:31
Updated: 2026-12-11T17:38:31
---
## Reproduction and root cause
At skills dfe79613344cd7fc985b3074a501b1cc054e6a0b, integration.md lines 16-19 and distribution.md lines 17-18 and 38-41 state unscoped Ontology API enablement as an OSDK-wide requirement. Official use-osdk page has separate Enable Ontology APIs and Scoped token mode [Beta] sections; the QA/Architect same-byte GET returned HTTP 200, 224505 decoded bytes, SHA-256 8000af796eca0a10bff3ce9248682475110a6868ed647b54f28b2e552712c39c. Expected: unscoped route needs ISO or authorized role enablement; scoped beta, only if available and selected in SDK Token mode, needs no additional approval; user resource grants remain. Actual guide prose omits the token-mode branch. This is a documentation defect; no application log or tenant run exists. Source response metadata and exact guide hashes are in ticket description and Q202 Architect 20261211-173053.
## Plan
Read approved DESIGN-070, BA-DES-015 and SA-DES-014; edit only integration.md and distribution.md in isolated dfe7961 worktree. Condition setup and failure guidance on selected token mode, keep beta and enrollment limits, preserve navigation and six headings. Run focused local documentation/navigation checks and diff check, record exact hashes and OWASP self-review, then request independent Tech Lead/Architect review and QA fixture retest. QA owns expected.json. Formal source verdict remains PENDING.
