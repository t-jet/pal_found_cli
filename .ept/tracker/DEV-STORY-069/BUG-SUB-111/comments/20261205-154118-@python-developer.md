Subject: Read-only 14-page residual regression inventory
Created: 2026-12-05T15:41:18
Updated: 2026-12-05T15:41:18
---
## Separate source-silent regression inventory
Compared reviewed 55926d6 to scoped a648a7b. Historical renderer had 17 fallback notes; this BUG111 restores three. Remaining 14 current primary contracts have blank Purpose sections, though each prior note exists at 55926d6. For every listed operation, current register source_sha256 and doc_sha256 match the reviewed register; SDK source commit is 168d51910570b6966afa2320333ab36f6a3f7ccf. Read-only diagnostic JSON: .ept/tmp/bug111_wider_audit.json SHA-256 9f71b7d7a23ac6862e0fdcf754c9a6339e7dc153bb7efc05f56814decac5026e.

- v2.admin.GroupMember.add/remove: references/rest/contracts/v2/admin/GroupMember/add.md and remove.md.
- v2.admin.MarkingMember.add/remove: references/rest/contracts/v2/admin/MarkingMember/add.md and remove.md.
- v2.admin.User.get_current/profile_picture: references/rest/contracts/v2/admin/User/get_current.md and profile_picture.md.
- v2.language_models.AnthropicModel.messages: references/rest/contracts/v2/language_models/AnthropicModel/messages.md.
- v2.language_models.OpenAiModel.embeddings: references/rest/contracts/v2/language_models/OpenAiModel/embeddings.md.
- v2.orchestration.Build.create: references/rest/contracts/v2/orchestration/Build/create.md.
- v2.orchestration.Schedule.get_affected_resources/pause/run/unpause: references/rest/contracts/v2/orchestration/Schedule/get_affected_resources.md, pause.md, run.md and unpause.md.
- v2.orchestration.ScheduleVersion.schedule: references/rest/contracts/v2/orchestration/ScheduleVersion/schedule.md.

These 14 remain outside BUG111 five-path correction. QA/PM should triage separate defect and source review before any 425-operation claim.
