Subject: 2026-12-05 V18 isolated host candidate for independent pre-execution review
Created: 2026-12-05T11:23:03
Updated: 2026-12-05T11:23:03
---
## Developer handoff

Created isolated `.ept/tmp/rest089_host_v18_collect_candidate/` from 23 V17 flow-bound files and the reviewed V18 public packet. Flow SHA-256 `32e287d2714c037a016d3774e26bc7bc20f83bf46713d8d96483a0597ec33f85` binds 28 files; gate SHA-256 `c1f524e3572ff8277c37fcfbe3a805fa2c1663edaf07cd0e80d0d186e0d53e96`. V18 metadata SHA-256 `ab5890a5accb5921ad836f1440e7c9931078381e1e3f5e513e86e6285546d12e`; approved feedback SHA-256 `b8dac841fdbe31493fad4876528456ab1250df99cbc71fc308adb8a3bd4518b4`; QA static and safe v2 report SHA-256 `98adc966428924408a4a69ab94468b77c7cdbb6d31bc8971f53d1d1bcae25b01` and `8d5c18b1f7cd9edbb458f4016e6cb3283cc3c4864936631cc62cce28f0db5d84`. Gate binds same reader identity, V17 metadata and host lineage, one changed A08.py and 89 unchanged files, all 49 public feedback task and prior submission digests, revision 7 source and 557 planned probes.

## Nonexecuting verification

Windows PowerShell, Python 3.11.9, SDK 1.101.0. Copied all 28 bound files and flow manifest into disposable `.ept/tmp/rest089_host_v18_preflight_copy/`; copy hashes equal candidate hashes. `python -B .ept/tmp/rest089_host_v18_preflight_copy/check_rest089_v18.py --approved-flow-sha256 32e287d2714c037a016d3774e26bc7bc20f83bf46713d8d96483a0597ec33f85` exited 0. Revision 7 pre-import check passed; 49 cases, 90 exact submitted hashes and 4,371 public stage hashes passed. Fourteen wrong version/hash/feedback/inventory/root/identity/lineage inputs rejected. After controls, canonical and copy each contain only 28 bound files plus flow manifest; canonical reader runtime and `qa_observations_v18.json` remain absent. V17/V16b hosts and frozen submissions were read only. No reader code, A07 denial, guarded collect or QA score ran in this handoff. Request independent Tech Lead and Architect review of exact flow and gate before QA collection. No semantic or formal acceptance claim.
