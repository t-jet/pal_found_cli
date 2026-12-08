Subject: Current si7 guard audit and pending formal test
Created: 2026-11-30T21:09:38
Updated: 2026-11-30T21:09:38
---
## Verification
- At clean local si7 571953c, pinned SDK 1.101.0 and PyArrow 23.0.0, focused DEV-065/UNITTEST-064 suites: 63 passed, 1 formal candidate test deselected. The 421 distinct registered scripts run under process denial; unreachable and caught-failure fake-PASS controls, path restoration, source closure, and contract supplement mutations pass.
- Running formal_domains.py against exact si7 exits 1 on changed accepted Query behavior bytes. Release verifier also rejects 164 QA/provenance-pending operations and 104 stale behavior asset rows. No unit-test fix should turn that expected failure into a pass. No files changed in this audit. UNITTEST-064 remains In Progress pending independently reviewed formal evidence and 425-candidate run.
