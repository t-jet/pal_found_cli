Subject: Build technical harness optimized-mode correction ready for rereview
Created: 2026-12-12T23:08:33
Updated: 2026-12-12T23:08:47
---
## 2026-12-12 developer correction

Root cause: Python assert statements guarded accepted case, Git and asset digests, SDK request/response, named errors, network denials, and child results. Python -O removed them; malformed request passed.

Exact isolated commit e874c7c (parent 0f2f47f) changes only build_delta_technical.py and test_offline_rest_build_delta_technical.py. All 38 runner assertions now raise explicitly when false. Added optimized-mode negatives for method, path, authorization and body digest, plus PYTHONOPTIMIZE=1 supervised-child propagation with per-child observed optimization level. SDK 1.101.0 focused tests: 10 passed; Ruff, compile and diff --check passed. No QA six-row run or formal acceptance claimed. Ready for independent Tech Lead rereview. Security self-review: no secrets added, synthetic token remains redacted, no new network path, denial checks remain active under optimized mode.
