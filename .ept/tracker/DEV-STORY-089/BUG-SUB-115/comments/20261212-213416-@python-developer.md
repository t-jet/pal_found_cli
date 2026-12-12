Subject: 2026-12-12 approved AC3 defensive negatives candidate
Created: 2026-12-12T21:34:16
Updated: 2026-12-12T21:34:16
---
## Developer source-only candidate
Owner-approved option 2 AC3 now applies. Isolated .ept/tmp/rest089_safe_worker_v2_ac3_defensive is copied from reviewed V2; existing supervisor, verifier, protocol, public worker, historical hold, preflight approval, same-policy controls and reader approval are byte-identical to V2. Added only test_ac3_defensive.py SHA-256 6da9a7d703ec19a9898e53ad392915fffba245b917fa82c4e9741b882fe00204. Local isolated commit cde1c5e29b828d3e043b2774976fd7063f67d94a contains that test file only; copied V2 stage files remain review inputs, not new execution authority.
## Checks
Nonexecuting changed-reader check copies approved public bytes, changes only copy of reader.py, passes exact prior reader approval to supervisor.supervise and asserts reviewed-file rejection before mocked WSL Popen. In-memory oversized request is rejected by read_frame and Session before private fixture callback. Missing EOF causes bounded supervisor observation timeout and Session.finish rejects a non-EOF tail. Existing positive EOF/cleanup case remains in test_protocol.py. Full copied static suite: 18 PASS; Ruff PASS. Rehash comparison of thirteen existing source, public and receipt files against reviewed V2 found zero changes. No WSL, reader, control, SDK call or exploit reproduction.
## OWASP review and next handoff
Tests use fictional public input, private fixture callback stays out of changed reader copy, and subprocess launch is replaced with a failing mock. Frame cap and timeout failures remain fail-closed. No credentials, network calls, path broadening or production code change. Request independent Tech Lead or Architect exact-source review; QA then owns separately frozen nonexecuting controls and final defect evidence. Historical cleanup proof and arbitrary submitted-code isolation remain unclaimed. BUG115 and LINK02569 stay open.
