Subject: Reproduction, cause and scoped fix plan
Created: 2026-12-20T12:40:53
Updated: 2026-12-20T12:40:53
---
## Reproduction and cause
- Exact base 46aa9b9d178a93b7250f4eefabcd852a88c4cd12, Windows PowerShell, Python pytest. `python -m pytest -q tests/test_offline_skill_gate.py::test_distributed_skills_exclude_install_and_copy_prose` exits 1: the first regex matches `install` in pal-found-dev/references/pipelines/python-libraries.md.
- Current test scans every Markdown file for a bare install token. Architect DEV-STORY-094 comment 20261220-123806 confirms T38 Task Runner dependency sentence as an official Foundry fact. BA-DES-015 and SA-DES-014 restrict skill-bundle installation and folder-copy directions. Actual guard conflates that distribution rule with application dependencies.
## Fix plan
- Preserve T38 guide bytes. Narrow only tests/test_offline_skill_gate.py to skill-bundle install/copy directions or commands. Test exact allowed T38 sentence and actual bundle install/copy negatives. Run focused gate and independent review. Other two broad-suite failures belong to BUG-SUB-133.
