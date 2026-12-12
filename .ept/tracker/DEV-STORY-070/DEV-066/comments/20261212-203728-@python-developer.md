Subject: Version 19 prompt pin reproduction
Created: 2026-12-12T20:37:28
Updated: 2026-12-12T20:37:28
---
## Reproduction and cause
- Isolated skills worktree starts at reviewed QA v19 commit a07511a930f1a605afb460329d6d3a55ffb4dd13. QA prompt blob SHA-256 is 68e2d66fff355866e700ddcc6d926cea917c7aa8439b100aa5d639ef7afb929c. Tech Lead scoped fixture review passed in QUESTION-202 comment 20261212-203426.
- Focused test test_frozen_public_cases_project_all_journeys_and_audits fails at tests/test_offline_topic_acceptance.py:418: DEV-owned assertion still pins historical cfe3939391f4025f5809b17bcc0ab349bc3d1c54348a73c3e480b695f031fcf1. Actual reviewed QA prompt hash is 68e2d66f. Exit code 1, one failed and 22 deselected.
- Cause is stale DEV test metadata after QA v19 prompt revision. Planned correction changes this one constant; QA prompts and expectations stay byte-identical. Full TESTCASE-065 and QUESTION-202 approval remain pending.
