Subject: Combined v4 reader metadata binding for review
Created: 2026-12-01T03:39:42
Updated: 2026-12-01T03:39:42
---
## 2026-12-01 combined correction

- Copied reviewed BUG-SUB-074 v5 flow `623d1aff0fe7d077086e0cdc1f2a52140c401b8bb6862013f0c9d79b98e2120c` into isolated `.ept/tmp/rest089_bug075_final_v6/`. Only `observe_results.py` and `flow_manifest.json` differ. Collector SHA-256 `c0023ac92a16b414c1f14e9b7c10e3e1d5d88f2261253d1a77de45cdeb740743`; flow SHA-256 `371544bf5b4d682692a09cd41ecf78e7b3f408f4f140f8d72859543fbe24775e`. Nine other bound files match v5 byte for byte, including public prompt `cea27744d2c9000ba16622f58443ef03da7859b26d192bec9ffb5e8cc03f6c0d` and runner `452701486018ac3cb1cc6143249bb30f6cd59245859a1cd03cbb16cca78e80fd`.
- Bound QA-frozen reader v4 metadata SHA-256 `1cd668c1516455f70742e9a76ef0a64595cf8c47e1ea1f2d1e732cbb09a1f3b8`, version `v4`, named reader, prior v3 metadata SHA, final public prompt, UTC interval and exact 90-file inventory. QA freeze: TESTEXEC-083 `20261201-033647-@qa-engineer`.
- Non-executing preflight exit 0: revision 7 pre-import verification PASS, 32 bound files. `.ept/tmp/rest089_bug075_final_v6_controls.py` SHA-256 `2578609cdce9979484431464fc3fdfab06a61464eaad6add063ab7c32fb228f7` exit 0: valid inventory accepted; wrong hash, extra, changed or missing file, version, identity, prior SHA, prompt SHA and UTC mutations rejected. V5 adversarial controls exit 0: OP24 sync/async accepted, 10 adverse table controls rejected, 8 authored and 8 semantic annex positives, 31 annex negatives, 294 rubric dimensions retained.
- OWASP self-review: no credentials, network dispatch or access-control bypass added. Gate hashes metadata and every submitted file before execution, rejects symlinked metadata and submission files, and retains existing isolated reader host and denial controls. No formal collect or tenant call. Independent Tech Lead exact-byte combined review and QA guarded retest remain pending.
