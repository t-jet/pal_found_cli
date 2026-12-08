Subject: Fourteen-page correction and OWASP review
Created: 2026-12-05T15:53:42
Updated: 2026-12-05T15:54:12
---
## Scoped correction and review packet
Commit 024be3ed066d200690fc1176fc2ab9f111e42ba6, parent reviewed BUG111 6f1cf241. Sixteen changed paths: renderer, focused test, and exactly fourteen generated contracts. The remaining three BUG111 notes and Resource.restore warning remain unchanged.
Two clean SDK 1.101.0 renders A/B: 425 operations, 3,251 symbols, all 5,451 tracked bytes equal. Compared with prior three-note renderer output, only fourteen intended generated contracts differ. Every installed page has the same text as reviewed 55926d6 after CRLF normalization of its inserted purpose line; generator raw output A/B is byte-identical. Register SHA-256 a6144d4f0808bbb7cc6581f8638f44c7460099204a4857585c235993c2073cfe unchanged. Evidence log .ept/tmp/bug112_evidence.txt SHA-256 031dc24871724eb05e3f720d8594107ae861047f3bfad2c0c517c8934a9ff87d.

## Installed contract hashes

- references/rest/contracts/v2/admin/GroupMember/add.md SHA-256 19440b0c00823ddc850189bf18e2b046c330ffa4f9bb5fbf84411da66b3dea93.
- references/rest/contracts/v2/admin/GroupMember/remove.md SHA-256 356d6bee4aaf5c84259cbc7739acb10f6e357a63a3aafb85bf21e986bf53bb41.
- references/rest/contracts/v2/admin/MarkingMember/add.md SHA-256 5b7f5f5a684b0c2b1fe2fe08da7f7fb79f19a789595f3ff0b182eb0922de3f9d.
- references/rest/contracts/v2/admin/MarkingMember/remove.md SHA-256 034f445eec4baa83dee514b145be36c04930521ad2cab9a4954b3206768a8f9d.
- references/rest/contracts/v2/admin/User/get_current.md SHA-256 d545e68955920022f6b6567e99012be7228e3a37b55301c9d3e354b5fac943a1.
- references/rest/contracts/v2/admin/User/profile_picture.md SHA-256 da785f2255b103fbae55af88a434d103f192a8b8eb4b340a6cdbda41b288cac4.
- references/rest/contracts/v2/language_models/AnthropicModel/messages.md SHA-256 48bd3837e9f36a130a7809c0b814dd2278e4477d5a36698a2342eb9b9295dbe1.
- references/rest/contracts/v2/language_models/OpenAiModel/embeddings.md SHA-256 0f329c8dfc0f76823bd40f6ca69cbbb24c5c2dd452d6601adc5a2076746eeb27.
- references/rest/contracts/v2/orchestration/Build/create.md SHA-256 96fd11e0d67af9bde3db0119015b6170fabab2633f4385fc3b15fe9a9e635dd9.
- references/rest/contracts/v2/orchestration/Schedule/get_affected_resources.md SHA-256 4c61adf39bcd3145e3b1f874acd6111d161ec54d5bf65d0beb12f4a2a4877860.
- references/rest/contracts/v2/orchestration/Schedule/pause.md SHA-256 77cc021b1901e5df290930acc18d477032e2675ecc8244ae7c0e3b00ec6a2aee.
- references/rest/contracts/v2/orchestration/Schedule/run.md SHA-256 ae14ce298f4f6c7d30fd406c92bce6a6a4619d60cffb51e1a37b3bc3542cd420.
- references/rest/contracts/v2/orchestration/Schedule/unpause.md SHA-256 67128eb0efc933b6374b047201450ae6cd8ceb4b040de1a0e76181075b985703.
- references/rest/contracts/v2/orchestration/ScheduleVersion/schedule.md SHA-256 4de33326b544173954be13bef49ae9456e466c5e836cd6a4b9e7193bf04a796b.

## Checks and boundaries

Focused and adjacent pytest: 37 passed; Ruff and Git diff check passed. Existing requests and pytest-asyncio warnings were not suppressed. OWASP Top-10 self-review: static reviewed fallback prose only; no auth, authorization, input parser, network call, dependency, secret, deserialization, logging or command-construction change. No new trust boundary. Independent Tech Lead/source and QA verdicts pending. TESTEXEC-063 and G7 remain open; no 425-operation acceptance claimed.
