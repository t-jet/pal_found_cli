---
id: QUESTION-248
type: question
title: Approve exact pip-audit candidate PR and advisory CI
status: Closed
addressed_to: project-owner
created: 2026-12-11
updated: 2026-12-11
priority: High
assignee: project-owner
reporter: devops-engineer
time_spent_hours: 0.05
---

# QUESTION-248: Approve exact pip-audit candidate PR and advisory CI

## Question

Do you authorize DevOps to publish reviewed scanner candidate `695a2feb4db5f255b1dfec244874f4765a956b25` as a topic branch and open a PR against `pal_found_cli_tool` main, so normal GitHub Actions can install dependencies from PyPI and run pip-audit 2.10.1 against the PyPI advisory service? This authorizes remote ref readback, topic push, PR creation and its CI run only. It does not authorize merge, deployment, release, exception extension, waiver or a different candidate.

Option 1 (proposed): Approve bounded route. DevOps first verifies live main ref and exact ancestry; base or candidate change stops for renewed review. CI must demonstrate normal Ubuntu Python 3.11 graph, patched filelock, pip check, full scanner-inclusive inventory, live advisory results and all eight checks. Independent Tech Lead, Architect and QA examine exact CI evidence. Any later merge needs separate owner decision.

Option 2: Defer or decline remote and advisory access. Keep TASK-025 and release security acceptance held; no topic push or live audit.

## Research done

Q208 owner reply 20261130-115510 authorized local implementation and tests only, excluding push, external scanner service and deployment. Candidate `695a2fe` is a clean descendant of base `ef3c6cc`; scoped independent PASS comments TASK-025 20261211-170503 Architect, 170554 Tech Lead and 170706 QA. All retain release HOLD. Local feasibility comment 20261211-170948 confirms Windows and existing WSL lack a normal candidate graph. Historical Windows resolver report SHA-256 `67afd6f15ffc30b5fe140cc64426fc3b22ff14b97bc615875d95da3c4e233e31` shows proposed packages only. Hosted proof needs package-index downloads and pip-audit queries that disclose installed package names and versions to the PyPI service; no source or credentials should be sent. Three filelock exceptions expired 2026-12-02 and remain a security hold.

## Acceptance criteria

- Record Option 1 or 2 and exact permitted remote/network scope.
- If approved, recheck remote main, candidate and review continuity before push; capture PR, exact-head run, eight job conclusions and installed inventory. Stop on drift or failed gate.
- Preserve full scan, no skips/ignores, Bandit and other CI jobs. Do not merge or publish packages under this answer.
- If declined, keep security/release hold and no external action.

## Related documentation

`.ept/docs/document_index.md`; `.ept/docs/deliverables/qa/WORK-007-release-pin-plan.md`; QUESTION-207 reviewed controls; TASK-025 comments 20261211-170146 and 20261211-170948.

## Parent status

TASK-025 prior status In Progress; Blocks LINK-02531 and Question LINK-02530. Security/release hold continues while owner decides.
