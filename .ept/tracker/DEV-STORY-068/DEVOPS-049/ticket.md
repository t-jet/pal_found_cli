---
id: DEVOPS-049
type: devops
title: Publish bounded Production guidance pilot on dedicated skills ref
status: Closed
created: 2026-12-16
updated: 2026-12-16
priority: High
assignee: devops-engineer
reporter: devops-engineer
time_spent_hours: 1.5
---

# Publish bounded Production guidance pilot on dedicated skills ref

## Scope and owner decision
Project Owner approved option 1 in FEATURE-015 comment 20261216-144829-@project-manager, conditional on exact-tree QA, scoped BA/SA/QA amendments, independent CI trigger review, exact remote validation, stable ref, and parent pin PR. This ticket owns only DEV-STORY-068. DEVOPS-047 retains integrated G1-G7 release.

## Acceptance criteria
- Publish only reviewed skills candidate 868002730a81b5ab5f982b72c97e6ccd1470d674, tree 1b3f41240d7bd0e6cf9c8078cdd2958395096f48, descended from old parent skills pin 70494ee90177664b23a6565a7498dc6c1eae2778. Exact nine-path diff: four Production skill paths, focused test, two audit metadata files, Ruff config and dedicated-ref CI trigger.
- Bind independent source/QA evidence and reviewed WORK-027/028/029 pilot criteria. Keep P01-P06 synthetic versus live boundary; claim no tenant effect.
- Normal no-force push to feature015/release-production-068 only after independent preflight; verify remote exact SHA and stable reachability. GitHub Validate skills push run must report matching ref/head SHA and successful Ruff/full pytest with pinned SDK1.101.0 and parser source.
- One parent PR may combine reviewed scoped docs candidate b6965292 with the gitlink update. The exact parent diff from current remote main 782970b is limited to four reviewed documents (.ept/docs/deliverables/architecture/SA-DES-014-offline-development-knowledge/verification-and-delivery.md, .ept/docs/deliverables/business_design/BA-DES-015-offline-development-knowledge.md, .ept/docs/deliverables/qa/FEATURE-015-topic-acceptance-cases.md, .ept/docs/document_index.md) and one pal_found_cli_skills gitlink from 70494ee to exact validated release SHA. Require independent docs assembly review; no other paths. User merges reviewed parent PR; read back parent main pin and smoke validation.
- Record UTC timestamp, target, SHA, CI run/jobs, smoke output and rollback. Rollback target 70494ee via normal reviewed parent PR. Stop on mismatch.

## Deliverables and documentation
Dedicated skills ref and CI run; reviewed four-doc-plus-one-gitlink parent PR and post-merge readback; deployment/rollback evidence in ticket comments. Related docs: BA-DES-015, SA-DES-014, FEATURE-015 QA procedure and WORK-027/028/029 amendments. No broader G1-G7, PyPI or Conda claim.
