Subject: Developer reproduction and fix plan
Created: 2026-12-01T01:57:42
Updated: 2026-12-01T01:57:42
---
## 2026-12-01 developer reproduction
- Public prompt has no helper filename. Fresh SHA-bound inventory contains `_shared.py`; reviewed v2 `validate_gate` requires `_annex_support.py`, so `set(bound) == supplied` fails before collection.
- Native OP submissions also import `_shared.py`; the reviewed host delegates native runs to the original host, whose file guard denies that helper. Annex host hardcodes `_annex_support.py`.
- Windows PowerShell, Python 3.11.9, SDK 1.101.0; QA preflight log in TESTEXEC-083 comment 20261201-015509-@qa-engineer.
- Plan: copy reviewed v2 flow into isolated `.ept/tmp` candidate; bind exactly one safe helper filename and SHA from the gate inventory; allow that helper in native and annex host imports while denying other workspace files and network. Add positive frozen-inventory preflight plus hash-mutation, extra-helper, path, and network negatives. Obtain independent review before QA formal collect. No reader-file edits.
