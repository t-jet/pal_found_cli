Subject: Candidate fix and regression evidence
Created: 2026-12-01T02:32:16
Updated: 2026-12-01T02:32:16
---
## 2026-12-01 developer fix and review request

Root cause: annex host exported/allowed ORIGINAL/reader, while the blind reader's A07-A09 scripts read .ept/tmp/rest089_exec083_stage_20261123/reader_only/reader. The guard denied valid staged catalog, Connection create contract and LICENSE paths before useful comparison.

Candidate .ept/tmp/rest089_host070_071_candidate/ binds the exact staged reader root and 4,371 file hashes through public_reader_manifest.json SHA-256 5a9647bb02ac8347b9fdf1949747ef9e23391a26fc6249e1ff098fe5cf39421d. Each host validates the full inventory before reader import. Flow SHA-256 982787933f9d60d53215e85fdb4c6f5e30f56ce9511a4401892ecdafd759c16; annex host SHA-256 03f81a23298abc807dbb537054b4f55f4991bee18902ffa8fb587737797021b.

Synthetic A07-A09 staged reads passed. Private, unlisted, staged write, network and child process controls denied access; wrong public manifest SHA failed. BUG-SUB-068 helper and wrong-SHA controls passed. Original 49/557 report and frozen 90 reader hashes remain unchanged. Candidate/revision 7 preflight exit 0. No formal collect or remote call.

OWASP Top 10 self-review: hash-bound public file inventory, read-only guard, denied private access and egress retained. Audit hooks are a cooperative process boundary. Independent Tech Lead review and QA retest remain pending.
