Subject: Direct-target guard successor for TL rereview
Created: 2026-12-20T12:48:24
Updated: 2026-12-20T12:48:24
---
## Correction
- Successor 64cabc7 on 92388fe matches skill, bundle, SKILL.md, repository or pal-found-* as the direct object of install/copy/clone and related setup verbs. It no longer scans later clauses for a skill mention. Added exact allowed `Run npm install for the app; use the skill afterward.` and forbidden `Installation of the skill bundle is required.` controls. Earlier TL controls remain.
## Verification
- `python -m pytest -q tests/test_offline_skill_gate.py`: 10 PASS. `ruff check tests/test_offline_skill_gate.py`: PASS. `git diff --check`: PASS. Only test guard changed; T38 guide bytes remain. Request QA and TL rereview bound to 64cabc7; BUG remains In Progress.
