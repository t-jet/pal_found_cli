Subject: Iterator normalization fix plan
Created: 2026-12-11T19:05:42
Updated: 2026-12-11T19:05:42
---
## Reproduction and plan (2026-12-11)
- Environment: Windows project .venv, pinned SDK 1.101.0 overlay, PyArrow 23.0.0, guarded offline MockTransport. QA execution logs and exact first/frozen hashes are bound by TESTEXEC-083 comment 20261211-185107-@qa-engineer and BUG-SUB-114 body. Fresh V20 OP12 run again changed three ResourceIterator value hashes while method, path, body, status, closure and guard denial fields matched.
- Root cause: normalize() returns repr(value) for unconsumed ResourceIterator. Process-specific object identity changes the value hash and proves no page consumption.
- Plan: copy frozen V19 host into a new versioned .ept/tmp candidate; materialize ResourceIterator with explicit finite item/page bounds and stable JSON normalization. Preserve existing wire queue/denial controls and frozen V19 files. Run OP12 and OP18 in two fresh processes each, compare stable semantic hashes; test empty intermediate page and overbudget failure. Hand exact candidate and fixture hashes to QA and Tech Lead. Reader mode remains held by separate BUG-SUB-115 and Q225.
