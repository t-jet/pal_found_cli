Subject: 2026-12-12 versioned historical hold correction for review
Created: 2026-12-12T19:31:47
Updated: 2026-12-12T19:31:47
---
## Developer candidate
Created isolated .ept/tmp/rest089_safe_worker_v2 from prior source; canonical v1 and its failed run, hold, approvals and controls remain unchanged. V2 holds historical cleanup_hold.json with original SHA-256 0150f82e23d9041cb94328ff85212b0e8eced93954856064cf6b8b2fd1e271a4. V2 omits copied stale approval/control receipts; new independent approvals are required.
Supervisor SHA-256 8a302105a6a3d9819ca2297183c41afb017686f7924e6c9e24935ccf386dae8d; verifier SHA-256 69460b798722ad033255d1dda77966196bd19488b5fb58e92ed79844d6096c48; test SHA-256 6af8f543883aef1a4c7d2b9502ea65616010a24446de67512e2917ceee3f5ecf; versioned disposition SHA-256 0ebdf3d23cd1b8d64138cc70b20a7c89e9e3e64622757c6f848d99b1fc75662e. Runtime verifies original hold bytes, exact Architect 190943 and QA 191050 receipt identities, approved scope, and absence of any new nonce-named failure hold. New failure writes use exclusive nonce-named files and cannot overwrite historical hold. Verifier requires disposition digest in new approval file inventory.
## Verification and limits
Fifteen static/protocol pytest cases PASS and Ruff PASS for three changed Python files. Actual tracker receipt check accepted exact historical comments. Static call to capture_fixed_preflight stopped at missing new approval before WSL. No WSL, worker, reader, control, SDK request or retry executed. Existing full BUG115 AC and LINK02569 remain open. Request independent Tech Lead/Architect source review, then separate QA fresh preflight approval and same-policy controls.
## OWASP self-review
Access control: independent tracker identities and exact file hashes required before dispatch; old approvals unusable. Integrity: fixed original digest plus reviewed disposition inventory, exclusive new holds. Resource limits and egress: launcher timeout and confinement unchanged. No credentials or private oracle added to public worker. Exception paths remain fail-closed. No new injection, SSRF, unsafe deserialization or secret handling introduced.
