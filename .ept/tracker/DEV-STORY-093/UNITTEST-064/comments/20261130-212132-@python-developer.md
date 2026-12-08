Subject: Direct adverse controls added for REST acceptance
Created: 2026-11-30T21:21:32
Updated: 2026-11-30T21:21:32
---
## Evidence
- Commit `c92edc9` adds direct negative tests for stage, signature, wire alias, response mode, repeated cursor, empty intermediate page, stream byte budget and closure, uncertain upload/commit readback, and exhausted Build status budget. QA-owned fixtures remain unchanged.
- Exact SDK 1.101.0 overlay with PyArrow 23.0.0: guard suite 59 passed; combined REST suite 75 passed, 1 formal-candidate case deselected. Ruff, compile, and diff checks passed.
- Coverage of offline acceptance helpers: runner 95%, formal_domains 48%, combined 57%. Formal evidence paths remain pending; this is scoped unit evidence, not full UNITTEST closure.
- OWASP review: tests use synthetic responses and explicit public-network denial; no credentials, outbound calls, or access-control bypass added.
