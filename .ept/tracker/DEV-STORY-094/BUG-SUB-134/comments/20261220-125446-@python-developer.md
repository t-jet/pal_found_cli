Subject: Exact T38 exception replaces broad guard branch
Created: 2026-12-20T12:54:46
Updated: 2026-12-20T12:54:46
---
## Frozen candidate
- d09834d on exact 46aa9b9 baseline in isolated .ept/tmp/b134n. Only tests/test_offline_skill_gate.py changed; original three forbidden patterns are byte-identical. Exact T38 guide path must contain the official `meta.yaml`, but Task Runner does not install it. clause once; the guard excludes only those exact clause bytes before applying baseline patterns. Missing or changed clause fails closed. Guide bytes unchanged.
- Previous broad regex successors d830589 through 10b2b23 remain historical and are not for integration. TL agreed this narrower scope; other hypothetical grammar cases remain baseline behavior.
## Verification
- Full guard file: 10 PASS. Ruff: PASS. git diff --check: PASS. New control proves original matcher catches T38 raw clause and still catches three original forbidden bundle examples. Request QA and TL exact-commit rereview; BUG stays In Progress.
