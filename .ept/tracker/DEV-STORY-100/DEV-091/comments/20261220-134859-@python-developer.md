Subject: T15 implementation plan
Created: 2026-12-20T13:48:59
Updated: 2026-12-20T13:48:59
---
## Plan
- Use approved DESIGN-090 and WORK-045 source bindings. Edit only ontology/functions.md on isolated d9878b4 skills worktree.
- Add TypeScript v1 Jest default-file example for existing Arithmetic.add, with editor Test, commit Checks, missing-runtime and assertion-failure handling. Keep TypeScript v2/Python and prior DEV-STORY-064 behavior.
- Verify exact source claim, local links, synthetic test behavior and focused repository checks. Send frozen commit to independent CODEREVIEW-093; no tenant execution claim.
