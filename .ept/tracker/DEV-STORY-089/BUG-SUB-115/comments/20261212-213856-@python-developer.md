Subject: 2026-12-12 corrected missing-EOF static control
Created: 2026-12-12T21:38:56
Updated: 2026-12-12T21:38:56
---
## Developer correction after Tech Lead HOLD
Tech Lead BUG115 20261212-213725 correctly found prior missing-EOF test used an already expired deadline. Corrected isolated test_ac3_defensive.py SHA-256 fda207057c0efe976503bc64845a53e5c6f681438a0d5091572bbb4b8af49aa4; local successor commit c286175d530078101bbd3ee96d5ce12ff3e8a1c2, parent cde1c5e. After valid request and output frames, empty observation queue now waits against a future one-second deadline and must raise pipe stalled. Session stays output_received and stdout_eof_observed false. Paired positive puts an actual empty EOF frame in the queue, then finish succeeds with stdout_eof_observed true. This tests absent observation rather than surplus bytes.
## Verification and limits
Three focused tests PASS; full copied static suite 18 PASS; Ruff PASS. Thirteen reviewed V2 source, public and receipt files remain byte-identical. No WSL, worker, reader, SDK call or exploit reproduction. Request independent Tech Lead rereview of exact changed test before QA-owned frozen nonexecuting controls. BUG115 and LINK02569 remain open; historical cleanup and arbitrary submitted-code isolation unproven.
