Subject: 2026-12-05 developer repro and fix plan
Created: 2026-12-05T13:16:35
Updated: 2026-12-05T13:16:35
---
## Reproduction
At skills commit 540d2ea, DevModeSettingsV2.md lines 20-46 describes outer dev manifest and delegates nested widget fields to two GitHub files. The SDK manifest argument is typing.Any; one synthetic fixture shape cannot teach required fields or safe adaptation. QA triage 20261205-131355 and linked BUG-SUB-106 identify two blocking external sources. No tenant call.

## Plan
Read pinned official TypeScript source in memory, record retrieval URL/version/response SHA, and add local nested manifest field meaning to the DEV-STORY-091 owned guide only. Preserve Private Beta, typing.Any, optional fields, and source silence. Run the existing offline fixture and focused documentation checks in an isolated worktree; commit only the guide. Ask independent Architect/Tech Lead review and QA offline reader. Q228 declines durable source bytes; revised no-storage acceptance remains pending, so this fix cannot claim formal source PASS. BUG-SUB-106 owner reanchors audit after guide change.
