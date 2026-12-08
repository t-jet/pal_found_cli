Subject: Full registered REST example and fake outcome guards
Created: 2026-11-30T18:59:47
Updated: 2026-11-30T18:59:47
---
## New coverage
- Successor commit 987d437 adds test_every_registered_operation_example_runs_in_staged_skill and test_staged_runner_rejects_main_without_entrypoint_call. All 425 register operations map to 421 distinct scripts; each script executed under denied socket, HTTP and child dispatch with a required main-to-entrypoint call. Synthetic fake PASS without invoking verify is rejected.
- SDK 1.101.0 and PyArrow 23.0.0: 60 focused tests passed, 1 formal candidate test deselected pending QA. Ruff, py_compile and diff check passed. Existing dependency/pytest-asyncio warnings were not suppressed. No real external connection.
- UNITTEST-064 remains In Progress because remaining full formal candidate guard and ticket scenarios depend on pending independent domain QA.
