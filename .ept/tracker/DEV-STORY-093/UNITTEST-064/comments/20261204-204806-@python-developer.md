Subject: 2026-12-04 nested worktree regression and formal hold
Created: 2026-12-04T20:48:06
Updated: 2026-12-04T20:48:06
---
## 2026-12-04 nested worktree regression

- Commit `2d3127155a9b8fad1d577899311a3aee71a0c345` changes only `tests/test_offline_rest_acceptance.py`. Staged-runner tests now choose the approved workspace `.ept/tmp` even when the candidate worktree is nested under that folder. Focused three tests: 3 passed. Combined release/REST tests with the two current formal candidate cases deselected: 25 passed, 2 deselected. `ruff check`, `py_compile`, and `git diff --check` exit 0.
- The two formal tests remain intentionally red on current evidence: published report bindings cover 261 operations, seven accepted behavior/example asset hashes have drifted, and 164 operation QA records are pending. Full 425-operation acceptance and coverage threshold cannot be claimed. No QA-owned expectations or accepted ledger values changed. UNITTEST-064 remains In Progress.
