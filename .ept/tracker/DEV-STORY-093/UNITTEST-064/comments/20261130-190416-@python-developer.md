Subject: Staged example cross-case import isolation
Created: 2026-11-30T19:04:16
Updated: 2026-11-30T19:04:16
---
## Regression
- Commit 3774491 adds a two-example control: first script prepends its own path, second proves neither that path nor its directory remains visible. Runner restores exact sys.path snapshot after each case.
- Control and full 421-script fixture test passed with SDK 1.101.0 and PyArrow 23.0.0. Ruff, py_compile and diff check passed. No real network connection. UNITTEST-064 remains In Progress pending full formal candidate acceptance.
