Subject: 2026-12-05 V17 isolated host candidate for independent pre-execution review
Created: 2026-12-05T02:29:43
Updated: 2026-12-05T02:29:43
---
## Developer handoff

Created isolated `.ept/tmp/rest089_host_v17_collect_candidate/` from 18 reviewed V16b host files, with V17 feedback and QA static reports. Flow SHA-256 `aa435b58309170fc4e60031c69692f9c11462f412dc943246220accf9e459dcd` binds 23 files; gate SHA-256 `7b6ade49e29927fa2dbffe3e13c3740a83021512761938bd3486447bc9fea7dc`. V17 submission metadata SHA-256 `01e9fdac97ccb6063d98076227ad2d097e5d2f40e9e92182bee9180849967a34`; public feedback SHA-256 `6bfd4f29de25ae89016ce09c03690c5af29b9a0b9692a5de35226064df1adb03`; QA static and safe-annex report SHA-256 `2aa45ea643e825a2373b4ebe7bdda725830d66d1b455b99104f7555c353c32f3` and `5847baaf0b80d04bcf607867f6fc00ac47d814101076f149f763c30a8c208cf0`. Gate binds original reader identity, V16 metadata lineage, exact six changed/84 unchanged files, all 49 public feedback task and prior submission digests, revision 7 source, 557 planned probes and the reviewed 4,371-file public stage.

## Nonexecuting verification

Windows PowerShell, Python 3.11.9, SDK 1.101.0. `python -B .ept/tmp/rest089_host_v17_collect_candidate/check_rest089_v17.py --approved-flow-sha256 aa435b58309170fc4e60031c69692f9c11462f412dc943246220accf9e459dcd` exited 0. Revision 7 pre-import check passed; 49 case IDs, 90 submitted hashes, 4,371 staged hashes and 23 flow entries passed. Thirteen wrong version/hash/feedback/inventory/root/identity mutations rejected. Fresh `reader_assessor_runtime` and `qa_observations_v17.json` paths are absent. V16b canonical host and prior observations were read only; guard controls, reader submissions and QA scoring were not executed here. BUG-SUB-035 remains Closed. Request independent Tech Lead and Architect review of exact flow/gate before QA guarded collection. No semantic or formal acceptance claim.
