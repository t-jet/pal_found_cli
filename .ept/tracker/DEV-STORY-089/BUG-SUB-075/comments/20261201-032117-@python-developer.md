Subject: Scoped fix plan and reproduction
Created: 2026-12-01T03:21:17
Updated: 2026-12-01T03:21:17
---
## 2026-12-01 developer plan

- Reproduced by inspecting reviewed flow SHA-256 `7b8f76bc95a15c28e606e8462589d2adfbf15cbe6bb9d0a8042197c1be8d3b65`: `observe_results.py` binds `READER_METADATA_SHA` to v1 `7349f76f...` and `validate_gate` requires both gate and metadata bytes to equal it. Valid v2 metadata already differs (`3079e3c0...`); fresh v3 must differ. Static preflight rejects before reader execution, so no runtime application log exists. Windows PowerShell, Python 3.11.9, SDK 1.101.0; QA evidence is TESTEXEC-083 `20261201-031942-@qa-engineer`.
- Copy reviewed flow into isolated `.ept/tmp` candidate. After same named reader freezes v3 metadata, verify identity, version, 90 hashes, timestamps and public prompt binding; change only collector metadata binding. Preserve v1/v2 submissions/reports and revision 7, staged reader tree, comparator.
- Test valid exact v3 inventory and wrong metadata hash, changed/extra/missing file, and version mismatch without executing reader submissions. Refresh candidate flow manifest/hash. Request independent Tech Lead review and leave formal collect/semantic scoring to QA.
