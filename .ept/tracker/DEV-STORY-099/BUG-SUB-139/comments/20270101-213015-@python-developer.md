Subject: Root cause and fix plan
Created: 2027-01-01T21:30:15
Updated: 2027-01-01T21:30:15
---
## Root cause
The operator invoked the stale shared-checkout tracker CLI for BUG-SUB-137 Resolved at 21:22:00. That checkout's automatic-transition module predates merged 9d behavior. The same-second system comment records DEV-STORY-099 status=Resolved. Audited merged CLI keeps the story in Deployment in the isolated equivalent sequence. This is a tracker status error, not deployment evidence.

## Plan
Add a one-use CLI recovery command bound to current DEV-STORY-099, Q256 Closed, BUG137 Closed, BUG139 reviewed and DEVOPS056 Canceled. Verify exact children, link and comment history, merged engine hashes and unchanged state before writing only the story status. Test real isolated CLI positive, repeat and changed-state denials. Require independent Tech Lead and QA review before live use. Operators must use the absolute merged CLI and verify imported module hashes; newer code cannot disable an older checkout.
