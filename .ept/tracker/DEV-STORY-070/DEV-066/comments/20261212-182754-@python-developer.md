Subject: 2026-12-12 TL P1 harness correction
Created: 2026-12-12T18:27:54
Updated: 2026-12-12T18:27:54
---
## Correction after CODEREVIEW-066 HOLD
- Tech Lead comment `20261212-182410-@tech-lead` reproduced empty-anchor and claim-ID substitution bypasses in `ea4fcad`. Corrected both in isolated descendant `8d7e44c1485602afbebd12cbf88165f3d9f8ccb6`.
- Every source record and atomic claim now requires a nonempty local anchor before link resolution. The sorted, newline-delimited 248 approved QA v17 claim IDs are bound by SHA-256 `065f0128bdd62fdc54f49b270878e70432412ade300b79bc850fecdfcce45b88`; substitution at constant count fails. No QA expectation or source decisions changed.
- Modified only `tests/test_offline_topic_acceptance.py` SHA-256 `fdcaebfadbc1733026a72c6b083876139974fa6a5ab18eef50d6951a234a4721` and `tests/test_offline_topic_acceptance_guards.py` SHA-256 `07dd7c597a68f0da28385fa34ac043e2c71138a1d70e770e37ebb0d63cbce1df`. No files created or deleted.
- Exact QA-owned fixture remains SHA-256 `fa8deb12e3bc2515cd9fbcdfd1d91f3c61067e15ee2b5ae300784a711a8d9055`, uncommitted pending independent QA source review. Two targeted tests passed in 1.34s; full focused suite 45 passed in 89.52s; `py_compile` and scoped `git diff --check` exit 0. No external connection.
- Request independent CODEREVIEW-066 rereview after QA fixture commit. DEV-066 remains In Progress; no TESTCASE-065, Q202, G2, G5 or G7 approval claimed.
