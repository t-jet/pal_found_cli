---
id: BUG-054
type: bug
title: Exact scanner PR fails on duplicate pal-found-cli distribution
status: Closed
affected_version: 695a2feb4db5f255b1dfec244874f4765a956b25
created: 2026-12-11
updated: 2026-12-12
priority: High
resolution: Done
assignee: devops-engineer
reporter: devops-engineer
component: ci-security
fix_version: 896b2706
---

## Defect
PR #6 at reviewed commit 695a2feb4db5f255b1dfec244874f4765a956b25 fails normal GitHub Actions Security Scan before the live PyPI advisory query.

## Reproduce
At https://github.com/t-jet/pal_found_cli_tool/pull/6, inspect pull_request run 48832784863 at exact head. Security Scan job 150153635453 step 6 Audit complete installed environment exits 1 after successful dependency install, Bandit and pip check. Archived log .ept/tmp/task025_security_job_150153635453.logbin has SHA-256 d6f8174a121c3f20d5cb1bb32b4dbf7b68960cb75ad7dcb0fe17171e1c8e3285. At 2026-12-11T17:11:44Z it prints: Dependency audit blocked: duplicate installed distribution: pal-found-cli. Build Package job 150153917784 was skipped; six prior jobs succeeded. Hosted Ubuntu Python 3.11.18 installed pip-audit 2.10.1 and patched filelock 4.5.0.

## Expected versus actual
Expected: strict inventory represents each installed distribution unambiguously, includes application and scanner dependencies, then pip-audit queries PyPI and rejects skips or vulnerabilities. Actual: duplicate check aborts before advisory query.

## Acceptance criteria
- Identify the two pal-found-cli metadata locations in a normal Ubuntu editable install and distinguish duplicate metadata for one artifact from two real installed versions.
- Correct CI packaging or scanner inventory without weakening full installed-distribution equality, duplicate-version rejection, skip detection, vulnerability failure, Bandit or existing jobs. Preserve reviewed 695a2fe and historical nltk policy.
- Add positive and adverse tests for the root cause. Verify fresh normal Ubuntu Python 3.11 and 3.12 graph, pip check, patched filelock and exact installed inventory.
- Obtain independent Tech Lead, Architect and QA review of exact corrected candidate. Request fresh owner authorization before pushing a different commit; require exact-head and merged-main eight-check CI before TASK-025 acceptance. No merge, exception extension, waiver, deployment or release from this ticket.

## Related documentation
.ept/docs/document_index.md; .ept/docs/deliverables/qa/WORK-007-release-pin-plan.md; TASK-025; QUESTION-248; BUG-051 precedent; tool .github/workflows/ci.yml, .github/scripts/check_pip_audit.py and pyproject.toml.
