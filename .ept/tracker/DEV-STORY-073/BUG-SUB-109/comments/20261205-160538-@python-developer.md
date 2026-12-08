Subject: Integrated local Governance candidate
Created: 2026-12-05T16:05:38
Updated: 2026-12-05T16:05:38
---
## Integrated local candidate
Candidate `06c7a7da5ee857960d67e7873f21f080080637d7` starts at reviewed `a648a7b0c5abfbac5bfb3ccf90e02a9cf153f105`. Sequential cherry-picks: BUG110 `0f11e80` to `ede2877`; BUG111 `f6353b6`, `8dbeb2c`, `6f1cf241` to `40bb2fa`, `4587385`, `0e9fe9c`; BUG112 `024be3ed` to `9e5cc0a`; archive `cc1d2cb` to `06c7a7d`. Worktree `.ept/tmp/governance_final_candidate_dec5` is clean; no push.

## Exact scope and verification
- 912 changed paths: 891 immutable archive paths under `maintainer/evidence/rest073/` plus 21 source, contract, behavior and test paths below. Archive-index SHA-256 `46ed0cfa4f7ebc66b0b6072e358798f3bf288666e82065288c120c87677d253a` lists all 890 archived original file hashes and 868 traces. `git diff --quiet` confirms archive subtree byte-equal to reviewed `cc1d2cb`.
- `git diff --quiet` confirms Folder/Project byte-equal to reviewed `0f11e80`; three BUG111 contracts byte-equal to `6f1cf241`; fourteen BUG112 contracts plus renderer/test byte-equal to `024be3ed`. No cherry-pick conflict.
- Pinned SDK 1.101.0, workspace `.venv`: 24 tests passed across catalog, acceptance, REST073 semantics and restore; 1,915 passed across REST073 domain, restore and acceptance guards. Ruff on modified Python passed. `git -c core.whitespace=cr-at-eol diff --check a648a7b..HEAD` passed.
- Release verifier on exact candidate remains BLOCKED: old domain candidate anchor, stale bundle/assets, 164 operation QA/provenance pending, 45 skill reviews pending and five topic asset hashes. Formal 48-row manifest/register, final TESTEXEC064 and G7 remain pending. Existing register and audit metadata are unchanged; no QA status promoted.

## Twenty-one changed source/test SHA-256 values
```text
.agents/skills/pal-found-dev/references/rest/contracts/v2/admin/GroupMember/add.md 19440b0c00823ddc850189bf18e2b046c330ffa4f9bb5fbf84411da66b3dea93
.agents/skills/pal-found-dev/references/rest/contracts/v2/admin/GroupMember/remove.md 356d6bee4aaf5c84259cbc7739acb10f6e357a63a3aafb85bf21e986bf53bb41
.agents/skills/pal-found-dev/references/rest/contracts/v2/admin/MarkingMember/add.md 5b7f5f5a684b0c2b1fe2fe08da7f7fb79f19a789595f3ff0b182eb0922de3f9d
.agents/skills/pal-found-dev/references/rest/contracts/v2/admin/MarkingMember/remove.md 034f445eec4baa83dee514b145be36c04930521ad2cab9a4954b3206768a8f9d
.agents/skills/pal-found-dev/references/rest/contracts/v2/admin/User/get_current.md d545e68955920022f6b6567e99012be7228e3a37b55301c9d3e354b5fac943a1
.agents/skills/pal-found-dev/references/rest/contracts/v2/admin/User/profile_picture.md da785f2255b103fbae55af88a434d103f192a8b8eb4b340a6cdbda41b288cac4
.agents/skills/pal-found-dev/references/rest/contracts/v2/audit/LogFile/content.md 4f2114436c4824443ec8e02ec81d60d3e89f082db812fbf17e54e46cb04e1462
.agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/ResourceRole/add.md e2592cc5c78c0b41c09b25c369798a9cbc3257523a21e7e05d35b10b357d838b
.agents/skills/pal-found-dev/references/rest/contracts/v2/filesystem/ResourceRole/remove.md 0d23f0f10ce4265284e46dd986bf6ceea222f421a557517aa74af486e559a4fc
.agents/skills/pal-found-dev/references/rest/contracts/v2/language_models/AnthropicModel/messages.md 48bd3837e9f36a130a7809c0b814dd2278e4477d5a36698a2342eb9b9295dbe1
.agents/skills/pal-found-dev/references/rest/contracts/v2/language_models/OpenAiModel/embeddings.md 0f329c8dfc0f76823bd40f6ca69cbbb24c5c2dd452d6601adc5a2076746eeb27
.agents/skills/pal-found-dev/references/rest/contracts/v2/orchestration/Build/create.md 96fd11e0d67af9bde3db0119015b6170fabab2633f4385fc3b15fe9a9e635dd9
.agents/skills/pal-found-dev/references/rest/contracts/v2/orchestration/Schedule/get_affected_resources.md 4c61adf39bcd3145e3b1f874acd6111d161ec54d5bf65d0beb12f4a2a4877860
.agents/skills/pal-found-dev/references/rest/contracts/v2/orchestration/Schedule/pause.md 77cc021b1901e5df290930acc18d477032e2675ecc8244ae7c0e3b00ec6a2aee
.agents/skills/pal-found-dev/references/rest/contracts/v2/orchestration/Schedule/run.md ae14ce298f4f6c7d30fd406c92bce6a6a4619d60cffb51e1a37b3bc3542cd420
.agents/skills/pal-found-dev/references/rest/contracts/v2/orchestration/Schedule/unpause.md 67128eb0efc933b6374b047201450ae6cd8ceb4b040de1a0e76181075b985703
.agents/skills/pal-found-dev/references/rest/contracts/v2/orchestration/ScheduleVersion/schedule.md 4de33326b544173954be13bef49ae9456e466c5e836cd6a4b9e7193bf04a796b
.agents/skills/pal-found-dev/references/rest/v2/filesystem/Folder.md 4a631cefbf835d106b3f78f044f3e62b6457811ebf26ec3231f8188ab0be349d
.agents/skills/pal-found-dev/references/rest/v2/filesystem/Project.md 9ebd8dcc32cf0b403ab24f7ac16abf3502f037f0425c5753e7e674501b25594f
scripts/offline_rest_catalog.py 57a0703d12c8aa162f030f0cc819c414e656d14f8121a98d211c5df872c61bd5
tests/test_offline_rest_catalog.py 49a05bac1393017b4391c0c631a44409b1b50ad151d8b8c09235706fcd483f4f
```
