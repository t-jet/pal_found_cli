Subject: Developer scoped fix and Resolved DoD reconciliation
Created: 2026-12-12T22:18:07
Updated: 2026-12-12T22:18:07
---
## Root cause and fix
- At 98c8bc6, guide attributed optional write to Vite resource discovery, while pinned getWidgetSetInputSpec.ts and ResourcesJson.ts produce read and requiredRead only; broader manifest type separately permits write. Developer corrected wording in f1f212a, then BUG-SUB-126 added the nested path and example in 8268c32. Exact current guide persists byte-identical through integrated 26489cd (git diff against 17c7f1d is empty for guide/register). Architect source/technical review BUG-SUB-126 20261212-214920 covers both Widget IDs.
## Regression and QA boundary
- On clean 26489cd, D:/app/Python/python.exe focused Widget pytest: 107 passed, 823 deselected; fake transport set-manifest example passed serialized request, decoded result and eight errors. RequestsDependencyWarning and pytest-asyncio loop-scope warning observed, none suppressed. No live tenant/network action.
- Fresh candidate-specific reader final QA BUG-SUB-126 20261212-221151 and independent Architect 221032: enable 6/6, set-manifest 6/6 PASS_SCOPED. Historical f1f set-manifest 4/6 FAIL_SCOPED retained. Current pointers checked by QA/TL BUG-SUB-125 220223/221605. Formal/TESTEXEC-065/G7 remain HOLD.
## DoD
- Indexed REST authoring contract, ticket source/design context, prior root-cause and review comments studied. No unresolved QUESTION; five links registered, including outgoing LINK-02650 to TESTEXEC-065. Report 0.05 hour for this focused reconciliation only; unknown earlier work excluded. Scoped developer fix and regression meet Resolved DoD. QA owns terminal closure and blocker-link removal.
