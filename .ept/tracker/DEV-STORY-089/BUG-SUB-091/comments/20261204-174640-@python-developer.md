Subject: 2026-12-04 isolated v8 execution-host handoff
Created: 2026-12-04T17:46:40
Updated: 2026-12-04T17:46:40
---
## V8 host candidate

Created isolated `.ept/tmp/rest089_host_v8_dec4/` from reviewed A06 host. Flow SHA-256 `b8976d842ab2f30cde808b688474661c5561e3fb0219b2d2ad2e005a7ba08746`; gate SHA-256 `e4d315fe6e6c554722fb5cdbe6a5130720a96f0385a146f38bdb3cee9fbf03ad`. Frozen v8 metadata SHA-256 `aed3165cfaa3543258968670aad7879c5325597ab273c033ed0e6e34740feca5`; exact 90 submitted file hashes verified after controls, including 47 approved changes and 43 unchanged v7 files. Native and annex feedback SHA-256 `ac0ab1fcc19b0afde35da56b8c402c61e7fa1f54f59b89a80d384cded1d39cf1` and `359f0377c4cd8c5e5d37effcdd1392d435bb1918fd25dbfd2457b0b4e3daed64`; prompt SHA-256 `83ebc743e79e015c61391f145922e83e7859f2a1ff95b3779e982ebe94e47ad2`. Gate binds reader identity, v7 parent metadata, candidate/source manifest, both packets and exact submission root.

## Controls and limits

Windows PowerShell, Python 3.11.9, SDK 1.101.0, local denied-network prepared runtime. `preflight` exit 0; `v8_gate_controls.py` exit 0 with exact inventory and ten rejected wrong version/hash/feedback/inventory/root/lineage inputs; `targeted_v8_controls.py` exit 0 for guarded OP01 sync ordinary and A01 annex; `guard_controls.py` exit 0 with filesystem/network boundary and A07 comparator two positives/eight negatives. Native child uses `-B` to keep frozen submission directory free of bytecode artifacts. Original v6 host flow remains SHA-256 `76e9a1ff71b0454a1ad31dd8129075216470e43eff405aa6247f0e36a662cfe0`. No full collect or semantic PASS claimed. Request independent Tech Lead review of exact v8 flow/gate before QA 49-case/557-probe execution.
