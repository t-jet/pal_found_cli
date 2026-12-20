Subject: Bounded guard successor for QA and TL rereview
Created: 2026-12-20T12:52:09
Updated: 2026-12-20T12:52:09
---
## Agreed control set
- Final candidate 10b2b23 on 64cabc7 keeps direct skill or bundle setup target matching. A fixed negative lookbehind permits exact safety sentence `Do not install the skill bundle.` An explicit named-repository URL pattern rejects `Clone https://github.com/t-jet/pal_found_cli_skills.git`. Plain repository clone, skill leaf copy and direct bundle install remain rejected. Official Task Runner fact, skill-based application dependency, and npm app install followed by skill use remain allowed. No guide or audit bytes changed.
## Verification
- `python -m pytest -q tests/test_offline_skill_gate.py`: 10 PASS with expanded control corpus. `ruff check tests/test_offline_skill_gate.py`: PASS. `git diff --check`: PASS. Request independent QA and TL rereview bound to 10b2b23. BUG stays In Progress.
