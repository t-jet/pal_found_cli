Subject: Scoped fix and local verification
Created: 2026-11-30T22:30:01
Updated: 2026-11-30T22:30:01
---
## Candidate
- Branch `codex/bug063-filesystem-space-role`, commit `6babd1ae361a635b32badd4bdef9e1a4228a4b94`, parent si10 `55926d6c752c3b69b7481946ca518991347f6028`. Worktree `pal_found_cli_skills/.ept/tmp/bug063_filesystem` is clean.
- Changed only `pal-found-filesystem/references/01-folder-project.md` and owning `maintainer/offline-knowledge-audit.json`. The guide now names space `Editor` or `Owner` before project creation and directs permission denial to role check and authorized administrator. Organization and marking checks remain separate. Current page SHA-256 `e31c468fee58c720633230352fc3c409a4265d2a48a50f7fceaa499d8a9a412f`, 177 lines.
- Audit top row binds current SHA/lines and records `UNCERTAIN` until fresh review. Nested historical whole-page review stays bound to old page SHA `769eca6c...`. QA-owned `expected.json` still has that old hash for A10 and needs QA rebind after independent review.
## Verification
- Frozen SDK 1.101.0 `project.py` SHA-256 `ec1dbe1c...` documents `CreateProjectNoOwnerLikeRoleGrant`; [official Projects and roles](https://www.palantir.com/docs/foundry/security/projects-and-roles) states space Editor or Owner for project creation.
- In-memory pre-fix/current regression probe confirmed missing old prerequisite, present current prerequisite/recovery, current audit hash/line match, preserved historical review SHA. Exit 0.
- Three focused audit/navigation/inventory tests passed. Full `tests/test_offline_topic_acceptance.py`: 8 passed. `git diff --check` passed. No reader or tenant execution.
- OWASP review: documentation-only change; no executable path, credentials or network call added. Guidance requests authorized space access and does not suggest bypass.
Independent Tech Lead source/diff review and QA current-page rebind remain required before closure.
