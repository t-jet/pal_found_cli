Subject: 2026-12-04 developer Open DoD and v9 plan
Created: 2026-12-04T18:26:28
Updated: 2026-12-04T18:26:28
---
## Developer readiness
- Reviewed indexed SA-DES-014 section 3.2 and verification gates, DEV-STORY-089, BUG-SUB-096 history, and parent/TESTEXEC links LINK-02389/LINK-02390. Exact v8 collect records 556 technical PASS and A09 FAIL; A09 trace SHA-256 41ae645edea8f956df8d79cff84b38765aaead5f739b6f7079dccf59c7f9e5d7 has PermissionError: reader process private file denied. V8 A09 line 11 hardcodes a private .ept/tmp reader path. Expected use of public staged reader only. Environment: Windows, Python 3.11.9, synthetic guarded reader, no live tenant. Reproduce command and full manifest SHA are in ticket body and QA 20261204-182122.
- Plan: preserve v8. Bind v9-a09 metadata and all 90 submission hashes in a separate gate/flow/host; enforce one-file A09 delta from v8 and prior metadata. Keep public reader and private path guards. Obtain independent TL review; QA then runs targeted A09 and full continuity in new runtime. No unresolved QUESTION or active Blocks link.
