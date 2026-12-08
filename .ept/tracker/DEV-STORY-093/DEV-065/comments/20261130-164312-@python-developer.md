Subject: Fix optimized import bypass in formal adapter
Created: 2026-11-30T16:43:12
Updated: 2026-11-30T16:43:12
---
## Tech Lead finding resolved
- CODEREVIEW-065 finding `20261130-164035-@tech-lead`: under `python -O`, `runpy.run_path` imported the verifier while stripping its `assert` checks. A nonempty changed-contract set with a missing supplement manifest returned success because the prior `__debug__` guard ran only in `__main__`.
- Successor commit `c5345041c1fe42ec735c65152a8dc880cab9f8c7` raises at module import under optimized Python. Direct CLI guard remains. A regression recreates the exact `runpy.run_path` then `verify_supplements` call with a missing manifest and requires nonzero exit.
- Focused pytest: 58 passed in 38.91 seconds. Ruff, scoped mypy, and git diff --check pass. a21a3be direct run passes 261 contract bindings; 13e5638 direct run exits 1 for the same exact 14 changed contracts without supplements. Clean isolated worktree, no historical reports or contract pages changed.
- OWASP review: change adds no network, credentials, or dynamic shell evaluation. Subprocess regression uses argument array and local synthetic Git fixture. Release verifier wiring remains separate; `scripts/verify_feature015_release.py::check_operations` still omits adapter call.
