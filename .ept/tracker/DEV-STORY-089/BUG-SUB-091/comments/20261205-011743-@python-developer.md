Subject: v16b host control correction, annex scoring pending
Created: 2026-12-05T01:17:43
Updated: 2026-12-05T01:17:43
---
## 2026-12-04 23:17 UTC: v16b annex handoff

- Isolated `.ept/tmp/rest089_host_v16b_collect/` removes obsolete bound v8 gate and guarded targeted scripts that cannot run against v16. Public A01-A07/A09 comparator, A08 expanded sample shape, reader guard and frozen v16 annex submissions remain bound. Flow SHA-256 `a0a7fec48ccb2b3a160c57e9c53be06a46cd29d652108d442a30f09cf9d00a22`; gate SHA-256 `05bf06713e93682d7c0ca44dcbe96733d1b65e7c8306cdc401a0b5752b935ed5`.
- Every applicable nonexecuting control passed with `python -B`: gate/check nine positives and 95 adverse, comparator 18 positives and 96 adverse, reader guard A07 two positives and eight negatives. Exact 90 v16 submission hashes and 18 flow entries rehash, revision7 old-stage pre-import PASS, 49 cases/557 planned probes. No targeted reader execution; v16b runtime/output absent.
- Full rationale and hashes on TESTEXEC-083 `20261205-011725-@python-developer`. Fresh Architect and Tech Lead pre-execution review requested. BUG-SUB-091 remains In Progress pending guarded lifecycle traces and independent six-dimension scoring; no formal acceptance.
