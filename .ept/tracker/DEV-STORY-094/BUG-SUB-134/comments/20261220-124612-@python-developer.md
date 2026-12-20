Subject: TL HOLD corrected in successor
Created: 2026-12-20T12:46:12
Updated: 2026-12-20T12:46:12
---
## Review feedback addressed
- TL comment 20261220-124444: added exact positive `Install skill-based application dependency from the project registry` and negative `Copy pal-found-dev to your agent workspace`. The prior regex falsely matched the former and missed the latter.
- Successor 92388fe on d830589 scopes bundle-target matching to 40 characters and includes pal-found-* skill leaf identity. During precheck a 120-character window also matched unrelated `sync definitions ... pal-found-ontologies` in platform concepts, so the shorter direct-instruction window is needed. T38 guide bytes remain unchanged.
## Verification
- `python -m pytest -q tests/test_offline_skill_gate.py`: 10 PASS; `ruff check tests/test_offline_skill_gate.py`: PASS; `git diff --check`: PASS. Only test guard file changed. Request independent QA/TL rereview of exact 92388fe. OWASP scope unchanged: test-only regex, no runtime, network or secret handling.
