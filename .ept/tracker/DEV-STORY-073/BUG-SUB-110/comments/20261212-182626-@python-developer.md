Subject: 2026-12-12 adopted ten-path and shared-dependency readback
Created: 2026-12-12T18:26:26
Updated: 2026-12-12T18:26:26
---
## Adopted-candidate readback, 2026-12-12

Read-only comparison of frozen 55926d6c752c3b69b7481946ca518991347f6028 with adopted 6ef87bb6eeb48f81163da648f70b320e3e6887d0. Diagnostic 9644639 had ten regressed paths; existing BUG110 and Core069 BUG111 corrections are already integrated. No file edit is needed in six domain-owned paths.

| Owner | Path suffix | Frozen SHA-256 | Adopted SHA-256 |
| --- | --- | --- | --- |
| Domain | Resource/restore.py | aa2495ac330d8a7b9f3499b1a8e2ac142242f2c0c714918de8a9ab7b556ff89f | same |
| Domain | filesystem/Folder.md | 4a631cefbf835d106b3f78f044f3e62b6457811ebf26ec3231f8188ab0be349d | same |
| Domain | filesystem/Project.md | 9ebd8dcc32cf0b403ab24f7ac16abf3502f037f0425c5753e7e674501b25594f | same |
| Domain | filesystem/Resource.md | 675410c8fa6ea907c387b23f2304758777ed292294cb87bc65c9ad165910e2d1 | same |
| Domain | third_party_applications/ThirdPartyApplication.md | 404a325dbf71df04cb2405550d6362b81be6180dc361093389f79507b470d868 | same |
| Domain | third_party_applications/Version.md | f49aaab995d1b363eb084ae7e5f89420402ef0f735baa6b25e3742efb5de880d | same |
| Core069 | audit/LogFile/content.md | 805019332d5bd40d0844e327e6fb9d0ffdc9dd6118c3b44acfdc04df8be3b106 | 4f2114436c4824443ec8e02ec81d60d3e89f082db812fbf17e54e46cb04e1462 |
| Core069 | filesystem/Resource/restore.md | 937bc251854f753f89657b04f30c97bfe1479f7c1e7bda7a1ac162e7a88e3b7d | same |
| Core069 | filesystem/ResourceRole/add.md | ecf70d9004c49e226b0062b3ae603f6af9c05e77aefd363c7562bcf4be21e817 | e2592cc5c78c0b41c09b25c369798a9cbc3257523a21e7e05d35b10b357d838b |
| Core069 | filesystem/ResourceRole/remove.md | cf1617fb7746487cefcd637d762daf9e9964a40c55444b357ac16fa2989e0d3f | 0d23f0f10ce4265284e46dd986bf6ceea222f421a557517aa74af486e559a4fc |

All three changed Core069 contracts become byte-identical to frozen after CRLF-to-LF normalization. This explains hash drift but does not permit byte carry. Full path root is .agents/skills/pal-found-dev; Domain paths are under examples/rest/073 or references/rest/v2, and Core069 paths under references/rest/contracts/v2. Recomputed 48 archived case bindings: 45 exact current matches and three changed contract IDs only: v2.audit.LogFile.content, v2.filesystem.ResourceRole.add, v2.filesystem.ResourceRole.remove. Prior Tech Lead scoped source review for these three at 938780e is BUG110 comment 20261211-183338.

## Q233 mapping and new shared dependency

The original ten-path affected set remains 32 direct IDs: Folder children/create/get/get_batch/replace (5); Project add_organizations/create/create_from_template/get/organizations/remove_organizations/replace (7); Resource add_markings/delete/get/get_access_requirements/get_batch/get_by_path/get_by_path_batch/markings/permanently_delete/remove_markings/restore (11); ThirdPartyApplication.get (1); Version delete/get/list/upload/upload_snapshot (5); LogFile.content and ResourceRole.add/remove (3). The other 16 are LogFile.list; ProjectResourceReference.add/list/remove; ResourceRole.list; ResourceTag.add/list/remove; Space.create/delete/get/list/replace; Website.deploy/get/undeploy.

Adopted 6ef also changes shared references/rest/authentication.md from frozen and reviewed 938780e SHA-256 21cf5c0319011cf8603358d08b10205b6e92f247da4e6ec871f7526a01618a7c to c4a3825ff72d3010661693e336200bb29f978b0cc5dbec5095204ccbf1168b31. Diff adds SDK sign_out failure and cleanup behavior. All 48 REST073 contract pages link this shared page. It is outside ten-path defect and archived direct bindings, so the exact 32/16 historical mapping is not a complete final-candidate transitive continuity verdict. Independent reviewer must classify the changed shared fact against all 48 at final SHA, alongside model/error and navigation dependencies.

Q234 owner approved narrow NOT_TRASHED variance, with ancestor effects still pending. Fresh TESTEXEC-064 guarded 48-case reader and Tech Lead/QA final candidate review remain required. No historical TESTEXEC-067 PASS transfer, formal manifest, register status update, G7 or release claim. BUG110 remains In Progress.
