Subject: 2026-12-12 direct prose negative controls
Created: 2026-12-12T18:51:59
Updated: 2026-12-12T18:51:59
---
## Added regression controls
- On committed skills HEAD `81ce8de5df7dc6409ea90dd89ea9f57ac3710826`, tests now reject `Install skill.`, `Install skills.`, and `Copy the skill to your agent workspace.` while allowing application `npm install` and package dependency prose. QA fixture stayed byte-identical SHA-256 `85711320841763acb9d6d5672351ac3c1fba83929446557ff089e3304f5997de`.
- Focused 2 passed in 0.85s; six owned files 67/67 passed in 106.71s, no external connection. `py_compile` and scoped diff check exit 0. Only `tests/test_offline_skill_gate.py` changed, SHA-256 `821967b89254f8b7e390d475d5cead14c48221e1da2f9600cf4c75206e484e87`. Coverage threshold still unmeasured; keep UNITTEST-065 In Progress.
