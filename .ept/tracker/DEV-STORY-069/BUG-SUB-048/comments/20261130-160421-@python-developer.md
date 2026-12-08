Subject: Eleven source-silent contract fixes at 13e5638; review requested
Created: 2026-11-30T16:04:21
Updated: 2026-11-30T16:04:21
---
## Candidate `13e5638a5908291878353c416d7c77e49a38ed65`
- Parent reviewed `1aca688456862a1ee88f0c10912cde67ebd3baa7`; isolated worktree clean. Exact diff: eleven contract pages, core renderer, catalog regression. No behavior guide, formal report, source inventory, model page or other contract changed.
- Source-backed notes use the pinned SDK 1.101.0 signature, typed arguments/results, error and wire facts, plus existing domain guide outcome checks. Every note labels missing source purpose; no permission, scope, idempotency or tenant outcome invented.
- Full pinned renderer returned 425 operations and 3,251 symbols. Register-keyed regression now requires zero blank primary Purpose sections across all 425; before this commit 11 remained. `python -B -m pytest -p no:cacheprovider tests/test_offline_rest_catalog.py tests/test_offline_rest_073.py tests/test_offline_rest_075.py tests/test_offline_rest_087.py -q`: 2,227 passed, exit 0. Ruff passed. `git -c core.whitespace=cr-at-eol diff --check HEAD^ HEAD` passed. Existing CRLF contract format retained.
- OWASP self-review: renderer changes static prose only. No new runtime network calls, credential handling, input execution, access bypass or secrets. SDK/authentication behavior unchanged.

| Operation | Prior contract SHA-256 | Current SHA-256 |
| --- | --- | --- |
| `v2.audit.LogFile.content` | `ce968a9268bd725df68b4cde4d5a6047269027412090ac26c5f0e406b7960e9f` | `7ea69caaff9a8e46bf58e9ca83370d1381ce5f2e1811314a4c01836b41e3fe26` |
| `v2.filesystem.ResourceRole.add` | `9946322c7884aa92a96cf288ffe08ac79bb889aba08cbbb4b6f58e7c594f048a` | `ecf70d9004c49e226b0062b3ae603f6af9c05e77aefd363c7562bcf4be21e817` |
| `v2.filesystem.ResourceRole.remove` | `bb2ef04c620aa7ce76fd27c360c4d6397a73b27390241d2eab846fe541963850` | `cf1617fb7746487cefcd637d762daf9e9964a40c55444b357ac16fa2989e0d3f` |
| `v2.language_models.AnthropicModel.messages` | `f4574d8ad7de1b2931983cbfe16261e1dcca66e3901d412e23e295970899e1d4` | `752a26c9a8cccda80e4f11035ffc88a3d9b7818031fa94a9fd6bde4db7022986` |
| `v2.language_models.OpenAiModel.embeddings` | `0aeb614c92c3f6b051ff5a4f035d949f9c8dbaa2b626aee3adcf1ff63280e058` | `f4d4668f6550c6c19c67a20d5e97f00787ee47e8a7fbeb009e7a72a7a13ef314` |
| `v2.orchestration.Build.create` | `f2d0d140d01fec67c4411a5eaa262c87131185437a4dcadfe5b054fe09e93f64` | `2e4a92748ce98361c5a8cb87ab39ef68ee870711f84a56e8eb57540510e4bd95` |
| `v2.orchestration.Schedule.get_affected_resources` | `06b3ac86a1f596fc6bc472913822e95ad2ecfcbf2b4200a0f1747e70131ee3f2` | `ad85b2516a69f932300ba628fb472624dbc1354853f1a6b73d23166754fa5d23` |
| `v2.orchestration.Schedule.pause` | `efe6fc47040c0aea73bae501cb6b1711d4c6806974ee6e623cf2044705071631` | `70fc5d5590f19df1143ed7c14f6d0613b640c37c397069e15fd1d9738f4fef2e` |
| `v2.orchestration.Schedule.run` | `e602681098aa4bef06a673531c6b44235eed1a2964296cd71ab8a77538aa201d` | `4b2531bafc22f42a8c9ec8a6eb31b69ee2eac59efe43ec812de88eb18c106b31` |
| `v2.orchestration.Schedule.unpause` | `0c1f8376991a0417f2cbb9ecce170f52a05750734785c0f41a2aaec4ae6764d7` | `942c48acb4484ea892be460c5baf97bcbd6d4bc39e4a90e19415fd9b02a7830f` |
| `v2.orchestration.ScheduleVersion.schedule` | `90605dfd03e7b398a1991345bd6cf501a1206a791e203d7379a8ae3c361dbc67` | `b219de3ab17ab65650bebcce24abfb9e6428cf52f18bffe18faf9cb1c60b74e5` |

Eight F075/F087 historical formal rows bind prior hashes; preserve immutable reports. Require scoped independent domain QA supplement and adapter rebind before accepted-count transfer. Three Governance rows remain pending formal QA. Request Tech Lead code/source review, then QA retest exact new SHA. No whole release or live tenant approval.
