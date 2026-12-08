Subject: Scoped projection root cause before correction
Created: 2026-12-04T15:37:38
Updated: 2026-12-04T15:37:38
---
## Root cause and scope
`project_reader_case` copies `adverse_variants` whole, so private nested `expected` reaches the fail-closed check and blocks J08. `stage_skill` and `write_reader_packet` use a `pal-found-` prefix, which excludes the valid `pal-found` root skill for A01. I will project documented public adverse fields, keep nested result fields rejected, and validate the exact twenty owning skill names. Successor remains isolated at 41b4b27 ancestry; QA prompts and expected results remain untouched.
