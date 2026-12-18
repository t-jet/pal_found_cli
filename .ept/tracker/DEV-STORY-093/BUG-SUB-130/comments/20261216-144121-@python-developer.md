Subject: Root cause and fix plan
Created: 2026-12-16T14:41:21
Updated: 2026-12-16T14:41:21
---
## Root cause and fix plan

At 01eef3d, verify_v2_supplements passes operation IDs and operation-keyed rows to verify_batch_packet, which expects case IDs. Shared artifact membership repeats this mismatch. The approved GroupMember two-row packet fails before receipt checks. Fix only verifier case-ID projection and shared membership; retain operation binding in row and receipt validation. Add integrated positive and wrong-case negative test. Original public/evidence bytes stay intact.
