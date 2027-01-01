Subject: Second recovery root cause and plan
Created: 2026-12-28T23:55:43
Updated: 2026-12-28T23:55:43
---
## Root cause
Explicit Blocked-to-Deployment update on 2026-12-28 used old shared checkout tracker engine. CLI comment 235020 records Deployment; system comment 235021 records incorrect Resolved. Current story is Resolved with no prior_status or Blocks link, so existing Blocked-only recover-stage cannot apply.

## Plan
Implement exact DEV-STORY-099 one-off Resolved-to-Deployment CLI mode from reviewed parent main b3a9adc. Require recorded history, Q256 Question link and status, closed QA, canceled DEVOPS, BUG137 awaiting live witness, no blockers, and exact merged engine source. Audit attempt; recheck current ticket, children, links, history before atomic status replacement. Deny repeat, changed state, and write failures. Test isolated positive and negative paths. Live tracker remains untouched until independent review and merge.
