Subject: Dec 12 exact Purpose supplement blocker map
Created: 2026-12-12T19:19:19
Updated: 2026-12-12T19:19:19
---
## 2026-12-12 candidate checkpoint

- Candidate `81ce8de5df7dc6409ea90dd89ea9f57ac3710826`; isolated worktree clean. No owned file changes or commit. `formal_domains.py` SHA-256 `6a757c6b08e9cae06adc757ca8bd87c8c8a50e5927ca05359b9bf4455c838b2e`.
- Focused `test_offline_rest_acceptance.py` plus guards: 79 passed, 1 failed, exit 1. The failure is the existing formal candidate gate. It verified eight historical partitions, 261 IDs, 6,316 PASS checks and 337 candidate behavior/example blobs, then rejected 14 changed Purpose contract pages without reviewed supplements. Ruff and Python compile on scoped harness passed.
- Historical 261 remain evidence with candidate contract continuity held. Remaining 164 IDs: REST073 48, REST081 22, REST083 25, REST089 40, REST091 29. QA-scoped 76-domain work does not promote formal acceptance. No 425, TESTEXEC-064 or G7 claim; statuses remain In Progress.

### Changed contract map

- v2.admin.GroupMember.add | F071-09 | references/rest/contracts/v2/admin/GroupMember/add.md | old `c74fd2d7b0a89f7e0172638e9b56819cb7d22665d71e2aa53ced2a538ac13e71` | current `19440b0c00823ddc850189bf18e2b046c330ffa4f9bb5fbf84411da66b3dea93`
- v2.admin.GroupMember.remove | F071-11 | references/rest/contracts/v2/admin/GroupMember/remove.md | old `689699b053d96fd2c142fcba02093ac742a5d027246449793343458a62467646` | current `356d6bee4aaf5c84259cbc7739acb10f6e357a63a3aafb85bf21e986bf53bb41`
- v2.admin.MarkingMember.add | F072-23 | references/rest/contracts/v2/admin/MarkingMember/add.md | old `47f0f24ce7026bacade106ffe3878beaa5839c3f78ac34de1624dc7cca79a8db` | current `5b7f5f5a684b0c2b1fe2fe08da7f7fb79f19a789595f3ff0b182eb0922de3f9d`
- v2.admin.MarkingMember.remove | F072-25 | references/rest/contracts/v2/admin/MarkingMember/remove.md | old `5f36b32e6f70c29fb53a386de74b1f43c2986974e6aea8d44a75e8aadcec01f0` | current `034f445eec4baa83dee514b145be36c04930521ad2cab9a4954b3206768a8f9d`
- v2.admin.User.get_current | F071-20 | references/rest/contracts/v2/admin/User/get_current.md | old `a0bf6a941c7fcef7b98772f8efc90f8bece9ea262aa7722d7f344b460ffeda51` | current `d545e68955920022f6b6567e99012be7228e3a37b55301c9d3e354b5fac943a1`
- v2.admin.User.profile_picture | F071-23 | references/rest/contracts/v2/admin/User/profile_picture.md | old `17e7b3fa4a650d2d5cda111473fdc25119b36bcf28377f08e530cead0b5bf956` | current `da785f2255b103fbae55af88a434d103f192a8b8eb4b340a6cdbda41b288cac4`
- v2.language_models.AnthropicModel.messages | F087-16 | references/rest/contracts/v2/language_models/AnthropicModel/messages.md | old `f4574d8ad7de1b2931983cbfe16261e1dcca66e3901d412e23e295970899e1d4` | current `48bd3837e9f36a130a7809c0b814dd2278e4477d5a36698a2342eb9b9295dbe1`
- v2.language_models.OpenAiModel.embeddings | F087-17 | references/rest/contracts/v2/language_models/OpenAiModel/embeddings.md | old `0aeb614c92c3f6b051ff5a4f035d949f9c8dbaa2b626aee3adcf1ff63280e058` | current `0f329c8dfc0f76823bd40f6ca69cbbb24c5c2dd452d6601adc5a2076746eeb27`
- v2.orchestration.Build.create | F075-11 | references/rest/contracts/v2/orchestration/Build/create.md | old `f2d0d140d01fec67c4411a5eaa262c87131185437a4dcadfe5b054fe09e93f64` | current `96fd11e0d67af9bde3db0119015b6170fabab2633f4385fc3b15fe9a9e635dd9`
- v2.orchestration.Schedule.get_affected_resources | F075-21 | references/rest/contracts/v2/orchestration/Schedule/get_affected_resources.md | old `06b3ac86a1f596fc6bc472913822e95ad2ecfcbf2b4200a0f1747e70131ee3f2` | current `4c61adf39bcd3145e3b1f874acd6111d161ec54d5bf65d0beb12f4a2a4877860`
- v2.orchestration.Schedule.pause | F075-23 | references/rest/contracts/v2/orchestration/Schedule/pause.md | old `efe6fc47040c0aea73bae501cb6b1711d4c6806974ee6e623cf2044705071631` | current `77cc021b1901e5df290930acc18d477032e2675ecc8244ae7c0e3b00ec6a2aee`
- v2.orchestration.Schedule.run | F075-25 | references/rest/contracts/v2/orchestration/Schedule/run.md | old `e602681098aa4bef06a673531c6b44235eed1a2964296cd71ab8a77538aa201d` | current `ae14ce298f4f6c7d30fd406c92bce6a6a4619d60cffb51e1a37b3bc3542cd420`
- v2.orchestration.Schedule.unpause | F075-27 | references/rest/contracts/v2/orchestration/Schedule/unpause.md | old `0c1f8376991a0417f2cbb9ecce170f52a05750734785c0f41a2aaec4ae6764d7` | current `67128eb0efc933b6374b047201450ae6cd8ceb4b040de1a0e76181075b985703`
- v2.orchestration.ScheduleVersion.schedule | F075-29 | references/rest/contracts/v2/orchestration/ScheduleVersion/schedule.md | old `90605dfd03e7b398a1991345bd6cf501a1206a791e203d7379a8ae3c361dbc67` | current `4de33326b544173954be13bef49ae9456e466c5e836cd6a4b9e7193bf04a796b`

Schema `feature015-rest-contract-supplements-v1`: one row per operation ID; case ID; old/new contract path and SHA-256; frozen SDK release/commit/source SHA; behavior/example path and SHA; reviewed ancestor content revision; four distinct case-author/executor/reader/reviewer identities separate from content author; Git-bound technical PASS, denied-file/network reader PASS with packet/allowlist hashes and decisions, and independent approval PASS. See durable `formal_domains.py` `verify_supplements` for exact field validation.

### DoD gaps

Formal 14-case supplements, 164 pending operation reports, full 425 aggregation, independent QA and final code review remain open. CODEREVIEW-065 exists and is linked; request independent review after formal evidence lands.
