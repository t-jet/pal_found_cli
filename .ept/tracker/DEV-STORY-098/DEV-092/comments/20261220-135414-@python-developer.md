Subject: Source-bound implementation plan
Created: 2026-12-20T13:54:14
Updated: 2026-12-20T13:54:14
---
## Plan
- Edit only references/pipelines/testing.md from published d9878b4. Add Code Repositories integrated test routing and Java batch setup/results from the three WORK-045 source hashes. Preserve existing Python pytest, .maestro and streaming limits.
- Add focused offline checks for Java route, Python existing guidance and local links under UNITTEST-091. Run focused suite and diff check in isolated worktree. Request independent CODEREVIEW-094 before closure.
## Scope
- WORK-045 BA design f9f88b65 and DESIGN-091 Closed. No live tenant, Java or Foundry CI execution claimed.
