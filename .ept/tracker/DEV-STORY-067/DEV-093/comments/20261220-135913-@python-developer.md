Subject: T31/T33 supplement implementation plan
Created: 2026-12-20T13:59:13
Updated: 2026-12-20T13:59:13
---
## Plan
- Use approved Architect design 20261220-135655, BA amendment 133816 and source review WORK-045. Edit only security/platform.md and security/compute-branches.md on isolated d9878b4 worktree.
- Add source-bound two-layout decision and plugin/agent role matrix, including denied prerequisites and no live-effect claim. Preserve existing branching content.
- Add focused synthetic unit checks for layout, roles, denial, local links, distribution prose and 300-line leaf limit. Run prior focused security checks. Send exact commit and hashes for independent CODEREVIEW-095. Shared navigation, audit and index remain other owners.
## Deliverables
Two guide leaves and focused public test. No raw retrieved page stored.
