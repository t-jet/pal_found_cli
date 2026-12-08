Subject: Fourteen contract evidence gaps
Created: 2026-12-05T20:40:43
Updated: 2026-12-05T20:40:43
---
## Accepted contract continuity at candidate 06c7a7da5ee857960d67e7873f21f080080637d7

DEV-065 formal adapter verified 261 historical operation IDs and 6,316 check rows, then rejected 14 changed accepted contract blobs without supplements. These are BUG-SUB-112 Purpose restorations. Current SHA-256 by owning formal partition:

| Partition | Operation ID | Current contract SHA-256 |
| --- | --- | --- |
| 071 | v2.admin.GroupMember.add | 19440b0c00823ddc850189bf18e2b046c330ffa4f9bb5fbf84411da66b3dea93 |
| 071 | v2.admin.GroupMember.remove | 356d6bee4aaf5c84259cbc7739acb10f6e357a63a3aafb85bf21e986bf53bb41 |
| 072 | v2.admin.MarkingMember.add | 5b7f5f5a684b0c2b1fe2fe08da7f7fb79f19a789595f3ff0b182eb0922de3f9d |
| 072 | v2.admin.MarkingMember.remove | 034f445eec4baa83dee514b145be36c04930521ad2cab9a4954b3206768a8f9d |
| 071 | v2.admin.User.get_current | d545e68955920022f6b6567e99012be7228e3a37b55301c9d3e354b5fac943a1 |
| 071 | v2.admin.User.profile_picture | da785f2255b103fbae55af88a434d103f192a8b8eb4b340a6cdbda41b288cac4 |
| 087 | v2.language_models.AnthropicModel.messages | 48bd3837e9f36a130a7809c0b814dd2278e4477d5a36698a2342eb9b9295dbe1 |
| 087 | v2.language_models.OpenAiModel.embeddings | 0f329c8dfc0f76823bd40f6ca69cbbb24c5c2dd452d6601adc5a2076746eeb27 |
| 075 | v2.orchestration.Build.create | 96fd11e0d67af9bde3db0119015b6170fabab2633f4385fc3b15fe9a9e635dd9 |
| 075 | v2.orchestration.Schedule.get_affected_resources | 4c61adf39bcd3145e3b1f874acd6111d161ec54d5bf65d0beb12f4a2a4877860 |
| 075 | v2.orchestration.Schedule.pause | 77cc021b1901e5df290930acc18d477032e2675ecc8244ae7c0e3b00ec6a2aee |
| 075 | v2.orchestration.Schedule.run | ae14ce298f4f6c7d30fd406c92bce6a6a4619d60cffb51e1a37b3bc3542cd420 |
| 075 | v2.orchestration.Schedule.unpause | 67128eb0efc933b6374b047201450ae6cd8ceb4b040de1a0e76181075b985703 |
| 075 | v2.orchestration.ScheduleVersion.schedule | 4de33326b544173954be13bef49ae9456e466c5e836cd6a4b9e7193bf04a796b |

BUG-SUB-112 source and structural QA closure does not provide contract-specific blind reader observations. TESTEXEC-063 remains In Progress. Preserve historical formal reports; plan distinct technical, reader, and independent approval evidence for these changed bytes or repeat full owning-domain QA. DEV-065 details in comment 20261205-204020.
