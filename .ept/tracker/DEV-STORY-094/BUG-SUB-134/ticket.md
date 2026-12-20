---
id: BUG-SUB-134
type: bug_subtask
title: Offline skill guard rejects official Foundry dependency fact
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.2
---

# BUG-SUB-134: Offline skill guard rejects official Foundry dependency fact

## Description

# False-positive offline skill prose guard

## Reproduction
At exact skills commit 46aa9b9d178a93b7250f4eefabcd852a88c4cd12 with pinned SDK1.101/toon1.2/parser b9c5, run pytest -q tests/test_offline_skill_gate.py::test_distributed_skills_exclude_install_and_copy_prose. The regex at tests/test_offline_skill_gate.py:26 matches any install token in Markdown. Full suite reports 744 PASS, three FAIL; this is one failure.

## Expected
Reject skill-bundle installation/copy instructions and commands. Permit accurate Foundry package dependency behavior. Exact T38 guide line41 says Task Runner does not install a Foundry package after meta.yaml; Architect confirmed official source fact. Guide bytes should remain.

## Actual
Guard rejects the official dependency sentence solely for token install.

## Acceptance
Narrow guard to bundle install/copy directions while retaining negative bundle controls; add positive T38 dependency sentence control. Re-run focused and full pinned validation on exact successor, independent Tech Lead/QA review. TESTEXEC086–088 held pending corrected candidate/reseal.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
