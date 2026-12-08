Subject: Adversarial staged verifier invocation controls
Created: 2026-11-30T19:12:28
Updated: 2026-11-30T19:12:28
---
## Review regression
- Commit 2a52fed adds exact Tech Lead unreachable-call plus fake-PASS case and caught-verifier-failure plus fake-PASS case. Both must raise from direct verifier invocation. Missing main call and cross-case import-path controls remain.
- Pinned SDK 1.101.0, PyArrow 23.0.0: 63 focused tests passed, 1 formal candidate test deselected pending QA. All 421 staged scripts passed. Ruff, py_compile and diff check passed. No real network connection. UNITTEST-064 remains In Progress.
