Subject: 2026-12-04 developer root cause and v9 candidate handoff
Created: 2026-12-04T18:29:22
Updated: 2026-12-04T18:29:22
---
## Root cause and correction candidate
- V8 A09 uses a hard-coded private `.ept/tmp` reader path. The guarded collector correctly denies it; exact frozen trace SHA-256 41ae645edea8f956df8d79cff84b38765aaead5f739b6f7079dccf59c7f9e5d7 records PermissionError. This is a reader submission path defect, not evidence that private-path guard should change.
- Original blind reader supplied v9-a09 `REST089-A09.py` SHA-256 1ad7350ac67cdbeb08cc2896c172c43226b63597eada08c85d0e9e0e13cf61bf, using host-provided REST089_READER_ROOT and no private-path literal. Developer prepared separate `.ept/tmp/rest089_host_v9_a09` gate SHA-256 710a99da24a998156fabd91e0c34521e3b0ddd50a0af0ba993b62a1d1ea92767 and flow SHA-256 6f5c4f0df9e66c69c750bba5320bd210c0668382d0500f13a8755741d6c81d11. Nonexecuting preflight and gate validation exit 0: exact 90 submitted hashes, one A09 delta from v8, metadata lineage 2c2885aa24c7b84fc9452b5fc24ba9f72b94a8d7928ab1c54d2aa644d18af301, 4371 public reader files and three identities. Reader guard and other copied host files remain byte-identical to v8. New runtime/output absent.
- Independent Tech Lead review and QA targeted/full guarded regression remain pending. No time_spent_hours or Resolved transition yet because regression DoD is incomplete. Frozen v8 and QA outputs untouched; no semantic or formal acceptance claim.
