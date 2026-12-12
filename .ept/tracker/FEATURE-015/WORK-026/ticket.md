---
id: WORK-026
type: workitem
title: Version changed REST case-author provenance
status: Closed
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: architect
reporter: architect
estimated_hours: 2
time_spent_hours: 0.75
---

# WORK-026: Version changed REST case-author provenance

## Scope

Correct WORK-023 general current-asset-delta schema when a historical accepted partition has no bound formal case manifest or several case artifact revisions. Apply only to computed changed asset operation IDs. Preserve immutable historical acceptance and unchanged operation rows.

## Acceptance criteria

- [ ] Deliverable: amend .ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md with deterministic historical acceptance artifact selection and case-author evidence fields.
- [ ] For an absent or ambiguous accepted author binding, require a fresh QA-authored, Git-bound case manifest and independent review for the current delta; do not infer historical author identity from register author_agent.
- [ ] Reject missing, conflicting, stale, or mismatched author evidence; leave unchanged accepted rows and WORK-021/022/023 historical results intact.
- [ ] Obtain BA, QA and independent Tech Lead exact-hash review; coordinate document index with BA owner. No verifier code, report edits, or operation promotion.

## Related documentation

BA-DES-015 section 5.1D; SA-DES-014 verification-and-delivery; FEATURE-015; WORK-023/024/025; DEV-065; BUG-SUB-123; TESTEXEC-065.

## Notes

Architect owns SA section only in isolated branch. BA owns index and BA wording.
