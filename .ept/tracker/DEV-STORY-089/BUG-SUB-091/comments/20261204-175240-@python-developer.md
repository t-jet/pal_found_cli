Subject: 2026-12-04 v8 collect-v2 host correction for Tech Lead rereview
Created: 2026-12-04T17:52:40
Updated: 2026-12-04T17:52:40
---
## Scoped correction

Created `.ept/tmp/rest089_host_v8_collect_v2/` without copying prior runtime artifacts. Flow SHA-256 `a0dc7b1c7b588927d541c9fdcf78d4424a6d050dc8818841ba8fafd7b8ac28d3`; gate SHA-256 `e4d315fe6e6c554722fb5cdbe6a5130720a96f0385a146f38bdb3cee9fbf03ad`. `full_runner_v3.py` exposes one runtime path for targeted controls; `targeted_v8_controls.py` assigns `targeted_control_runtime` to native and annex probes. Formal collector still owns `reader_assessor_runtime` and now rejects an occupied root before probes. Both paths are inside the new host. Existing v8 host flow `b8976d842ab2f30cde808b688474661c5561e3fb0219b2d2ad2e005a7ba08746`, original v6 flow `76e9a1ff71b0454a1ad31dd8129075216470e43eff405aa6247f0e36a662cfe0`, original control files and frozen submissions remain intact.

## Verification

Windows PowerShell, Python 3.11.9, SDK 1.101.0, local denied-network prepared runtime. New flow preflight exit 0 with source manifest and 4,371-file public reader tree; exact v8 metadata SHA-256 `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5` and all 90 submitted file hashes passed after controls. `v8_gate_controls.py` exit 0: ten wrong version/hash/feedback/inventory/root/lineage inputs rejected, occupied collect root rejected, competing output rejected. `targeted_v8_controls.py` exit 0: guarded OP01 sync ordinary and A01 annex returned PASS with four control files under `targeted_control_runtime`. `guard_controls.py` exit 0: filesystem/network denials and A07 comparator two positives/eight negatives. `reader_assessor_runtime` and `qa_observations_v8_dec4.json` remain absent, so QA has a fresh collect destination. No 49-case collect or semantic PASS claimed. Request independent Tech Lead rereview of this exact flow before QA execution.
