Subject: Dec 4 v6 inventory and flow binding
Created: 2026-12-04T15:26:08
Updated: 2026-12-04T15:26:08
---
## Correction and evidence
Isolated .ept/tmp/rest089_host_dec4/observe_results.py SHA-256 ba0fe38aa5d7d5d7e4a20044e7623ba18d7cf7b58b444f33142a78fe64f3f3d1 binds frozen v6 metadata SHA-256 b6296c8888ac2365e886c1a79a8e151900991b8ac4dde3d7e4b727ba65a4a9ef, reader identity, UTC interval, public prompt/feedback/fixture hashes and exact 90 submission hashes. Only A07 changed from prior inventory. QA gate candidate .ept/tmp/rest089_host_dec4/qa_gate_v6_candidate.json SHA-256 f707271f3eec781ff837994e8efef27199cb9c61d38cec0f0dfd17dc5a2fac02 passes non-executing validate_gate; QA must review and own final gate. Flow manifest SHA-256 07df011a7db04c53ff7286cc390b1ac7402b25462f2d2289d118a0be8fb10570 binds 10 execution files including new guard. Rev7 preflight passed 32 bound files. adversarial_controls.py passed OP24 sync/async, 10 adverse table controls, eight authored annex positives, eight semantic positives, 31 annex negatives and all 294 rubric dimensions.

Independent Tech Lead review and QA formal collect pending. No formal 40-operation acceptance claimed.
