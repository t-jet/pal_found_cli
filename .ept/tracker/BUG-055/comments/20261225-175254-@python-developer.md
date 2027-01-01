Subject: Audited missing-prior recovery candidate
Created: 2026-12-25T17:52:54
Updated: 2026-12-25T17:52:54
---
## Verified historical state
- Exact merged parent 582d359 CLI get from live workspace returns DEV-STORY-099 Blocked with no prior_status line. Merged handler prints prior_status when persisted; omission supports absent or empty saved field. System comment 20261220-150840 records status Blocked. QA 141119, PM 141217 and TL 150852 record earlier automatic Resolved and no deployment. Q256 is sole active blocker per CLI links. No tracker storage was read directly.
## Isolated fix
- Candidate b32483a06ab3cc19e5bc18c1bf7208f556be725e, exact parent 582d3595, in .ept/tmp/bug055_missing_prior. Adds explicit recover-stage --missing-prior mode for this one historical story only. Requires absent/empty saved prior, fixed actor/comment evidence, closed QA, no closed DEVOPS, exact Q256 links and no other active blocker. Attempt audit precedes atomic insertion of prior_status Deployment; story remains Blocked pending Q256 normal closure. Existing populated-prior mode remains. No live invocation or ticket mutation.
- Tests: recovery module 30 PASS; full tracker suite 474 PASS; Ruff and CRLF-aware diff-check PASS. Negative controls cover populated prior, unproven/changed history, other blocker, and existing fault paths. OWASP review: exact ID/state/comment checks and fail-closed rejection; no new general status bypass or external I/O. Independent Architect, TL and QA review required before publication/use.
