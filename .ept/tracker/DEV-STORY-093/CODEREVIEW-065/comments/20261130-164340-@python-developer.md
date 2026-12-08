Subject: Rereview requested for optimized import correction
Created: 2026-11-30T16:43:40
Updated: 2026-11-30T16:43:40
---
## Rereview request
- Review successor `c5345041c1fe42ec735c65152a8dc880cab9f8c7` over `224cb694`. Module-level `__debug__` guard blocks optimized imports before any assertion-based verifier can run. New regression reproduces `python -O` plus `runpy.run_path` plus `verify_supplements(nonempty changes, missing manifest)` and requires nonzero exit.
- 58 focused tests pass; Ruff, mypy, and diff checks pass. Direct historical a21a3be verifies 261 bindings. Corrected 13e5638 still rejects the exact 14 changed contracts. No real supplemental QA or Q205 reader approval claimed.
- Release verifier wiring remains separate: `scripts/verify_feature015_release.py::check_operations` omits adapter call. This rereview covers the two-file adapter correction only.
