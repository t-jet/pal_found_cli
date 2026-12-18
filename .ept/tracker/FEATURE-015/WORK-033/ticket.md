---
id: WORK-033
type: workitem
title: Rebind Compute QA document index after probe path correction
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: ba
reporter: ba
estimated_hours: 0.5
time_spent_hours: 0.5
---

## Scope
Rebind document_index Compute SA and QA entries to independently reviewed successor hashes after protected probe path correction. Preserve closed WORK-030 historical BA hash and parent topic 1707e41.
## Acceptance criteria
- Given SA and QA have corrected probe.py to compute071_qa_probe.py and received independent exact-hash reviews, when index is updated, then WORK-031 and WORK-032 successor hashes and review IDs match retained bytes.
- Given parent docs topic 1707e41, when clean successor is assembled, then only SA, QA and index bytes change; BA and gitlink stay identical.
## Related documentation
BA-DES-015 section 8.2, SA-DES-014 verification and delivery, FEATURE-015 topic acceptance cases, document_index, WORK-031, WORK-032, DEVOPS-050.
