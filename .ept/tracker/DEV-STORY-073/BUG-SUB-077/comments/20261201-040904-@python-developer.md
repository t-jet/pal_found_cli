Subject: Developer root cause and targeted semantic regression
Created: 2026-12-01T04:09:04
Updated: 2026-12-01T04:09:04
---
## Developer review, 2026-12-01 UTC
Root cause: v6 reader answer copied one generic recovery sentence across six fault types and left two J13 decisions without public prompt requirements. Reuse concealed fault-specific retry and mutation persistence choices; this is reader evidence, not a staged skill edit.

Same reader v7 answer SHA-256 `07e26aa7bc865353531c9bb9199b922703172ca26ae7406f531d17f649e894c4` repairs 288 generic error recovery branches and J13 inventory/declared-restore decisions. I reran `python -B .ept/tmp/testexec067_verify_v7_submission.py`: exit 0, exact 48 operation and 445 annex IDs, 868 unchanged observations, with 300 decisions and 108 citation changes in 290 scoped annex rows. QA v7b mechanical report SHA-256 `5996905ef4e9ada71e90b0bc442f284b90a6924bb8bdbd8dbab5a8ff2a617fb2` passes 493/493. Independent Tech Lead targeted review `20261201-035334-@tech-lead` confirms original fault and two J13 branches repaired.

Full semantic review still holds on separate 58-row BUG-SUB-078 and later findings. This ticket may enter developer Resolved for the scoped v6 defect, but its Blocks link and QA Closed gate must wait for the full rubric required by its acceptance criteria. No executable code, credentials, access control, network path or tenant operation changed; OWASP Top-10 implementation review has no changed code surface.
