Subject: 2026-12-04 scoped current-main correction
Created: 2026-12-04T18:50:47
Updated: 2026-12-04T18:50:47
---
## Implementation

Local isolated skills candidate c6181bf33ea2875d03e734a653e6adac3f884e94 descends exactly from main 0377ced59e1155724a79771cecb1c4e17a73b22c. Guide commit a003e58 adds seven T30 lines: direct datasource-backed Ontology outputs cannot be used on branches, a conditional dataset-backed route, and access/build/result checks. Official Pipeline Builder output guidance confirms the branch prohibition and Beta availability. Current page SHA-256 a39a818bb66beb0f8ed6d7e445dd51e572ef0645c5fb013964d6ca0be2a1e82e, 78 lines.

Audit commit c6181bf changes only current T30 page row and five URL line positions. Audit SHA-256 89e88db04de51710974bf08bed542580d7541a1c81320ae36dc7a0c95c9769ec. Current verdict remains UNCERTAIN. Prior independent 71-line review stays in review_history. All other audit values deep-compare equal to main. Worktree clean; no remote mutation.

## Verification

Focused documentation and offline topic guard tests: 20 passed, exit 0. Existing requests dependency and pytest-asyncio configuration warnings were emitted, none suppressed. Explicit regression assertions found branch restriction, dataset-backed recovery and failure row; page SHA/line count and all five URL positions matched audit. Git diff --check passed for both commits. No tenant action.

## Security and scope

OWASP Top-10 self-review: documentation and audit data only; no executable path, credential, network-on-import or access-control bypass added. Authorization and branch verification remain explicit. Main still contains an older external OSDK blanket statement; closed BUG038 reviewed a compatible Developer Console path on an isolated branch. That separate integration drift is referred to QA for current-release triage and is outside this two-file fix. Independent Tech Lead review and fresh full twelve-case reader remain required.

Measured developer interval 2026-12-04 16:45:07 to 16:49:56 UTC: 0.08 h entered in ticket. No historical effort inferred.
