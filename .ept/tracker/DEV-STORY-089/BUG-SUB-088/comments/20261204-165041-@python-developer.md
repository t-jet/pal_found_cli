Subject: Fix plan and reproduction boundary
Created: 2026-12-04T16:50:41
Updated: 2026-12-04T16:50:41
---
## Reproduction and plan

- QA's frozen v7 OP23 comma citation produces no parsed path; same syntax with unrelated page remains PENDING_REVIEW. Environment: Windows PowerShell, Python 3.11.9, SDK 1.101.0; scorer f0dbeca3b69612be349400185324cda4cb9b4a9b78009ca468fee92c214e6d36. No application log applies to this offline scorer; QA reproduction output is in comment 20261204-164852.
- Copy reviewed v1 into isolated .ept/tmp version. Parse exact colon and comma page tokens, fail closed for absent/malformed/traversal and wrong-page citation, bind each cited page to reader manifest SHA and exact case H2. Add focused controls, then test frozen v6 and v7 inventories. Preserve original scorer and submissions.
- Bind aggregate to v7 only if independent 90-file metadata preflight supports it. Record candidate hashes and hand exact bytes to Tech Lead. No formal semantic acceptance.
