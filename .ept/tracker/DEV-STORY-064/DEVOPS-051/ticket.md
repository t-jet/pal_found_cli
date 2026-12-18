---
id: DEVOPS-051
type: devops
title: Publish bounded Ontology 064 pilot on dedicated skills ref
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: devops-engineer
reporter: devops-engineer
time_spent_hours: 0.6
---

# Publish bounded Ontology 064 pilot

## Scope and owner decision
Project Owner approved option 1 in QUESTION-252 comment 20261216-160658-@project-manager. This ticket owns only DEV-STORY-064. DEVOPS-047 retains integrated G1-G7 release.

## Acceptance criteria
- Publish only reviewed skills candidate 0742318530a240ff08947398519f6c45d76f9d91, tree 469ba592, clean descendant of protected becf1e0e5443281adc3c97da5972c5d77082a911. Exact four-path diff: three safe public evidence archive files plus feature015/release-ontology-064 CI branch push filter. Owned Ontology guides/examples remain byte-identical. Private 3d3 archive and assessor bytes never enter remote Git ancestry.
- Bind TESTEXEC-066 independent scoped Ontology evidence, Architect 20261216-160324 and QA 20261216-160551 exact preflight, and approved BA/SA/QA release amendments. Private 13 receipts remain local transient custody; replay may be unavailable after .ept/tmp cleanup. No live tenant or integrated G1-G7 acceptance.
- Normal no-force push to feature015/release-ontology-064 after fresh exact preflight; verify remote SHA, full existing Validate skills CI at exact ref, and reachability.
- Parent PR combines reviewed BA/SA/QA amendments, index and exact validated gitlink from becf. User merges. Read back parent main pin and smoke validation.
- Record UTC, target, SHA, CI run/job, smoke output and rollback. Rollback target becf via normal reviewed parent PR. Stop on mismatch.

## Deliverables
Dedicated skills ref and CI run; reviewed parent docs/index/gitlink PR and postmerge readback; deployment and rollback evidence in ticket comments.

## Related documentation
BA-DES-015 offline development knowledge, SA-DES-014 technical design, FEATURE-015 QA procedure and document index; approved Ontology pilot amendments WORK-036, WORK-037 and WORK-038.

## Notes
Private receipts remain in transient local QA custody. This scoped pilot does not establish live tenant or integrated G1-G7 acceptance.
