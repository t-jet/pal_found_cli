# Self-Improvement Memory — Project Workflow Manager

## Improvement: Bound discovery to public tracker interface

Condition:

- When locating role instructions or skill files beside tracker storage

Action:

- Do search only `.ept/resources`, `.ept/agents`, or exact instruction paths. Don't enumerate `.ept` recursively; tracker paths remain CLI-only.

## Improvement: Remove generated ticket placeholders

Condition:

- When create inserts a complete authored description above generated TODO sections

Action:

- Do inspect CLI get output, replace body through documented `update --description-file`, then verify complete acceptance text without placeholder sections.

## Improvement: Handle failing GitHub check requests via BUG handoff

Condition:

- When a user reports a failing or red GitHub check, or any GitHub/CI state request

Action:

- Don't implement the fix yourself. Do: search the tracker for a matching ticket first; if none, diagnose read-only (fetch run/job/step logs via the GitHub API helper under `.ept/tmp`, never print the token); create a BUG with exact run/job IDs and step exit codes; promote it to Open; hand off to devops-engineer; independently verify the green result; then let QA verify to Closed.

## Improvement: Verify handoff agent claims independently

Condition:

- When a subagent handoff reports a success outcome that asserts an external state (CI status, published artifact, live check)

Action:

- Do re-check that external state yourself from the authoritative source (e.g. GitHub API run/job conclusions) before reporting the outcome as done. Don't repeat the agent's claim unchecked.

## Improvement: Check allowed fields before update --field

Condition:

- When closing or updating ticket with `update --field key=value` (e.g. `resolution`, `fix_version`) on type task or any other type

Action:

- Do read allowed fields from `type-info <type>` first. `resolution` is not allowed on task. Don't guess field names; use only fields listed for that type.

## Improvement: Register read-only inspection requests as task

Condition:

- When user asks for status/progress inspection or any read-only tracker reporting

Action:

- Do create a task ticket (or reuse matching one), promote to Open, record report as a comment, advance to Resolved then Closed. Don't produce the report without a ticket.

## Improvement: One-try retry after interrupted terminal command

Condition:

- When a tracker CLI command gets interrupted (Ctrl+C) or returns no output

Action:

- Do retry the exact command once and check exit code. Don't change the command or assume it succeeded.

## Improvement: Match review structure to ticket-type precedent

Condition:

- When ticket needs code review and the type is bug, not dev_story

Action:

- Do check precedent first (search closed siblings of the same type). Record review as a comment on the bug ticket. Don't create a CODEREVIEW sub-ticket; workflow defines CODEREVIEW only under DEV-STORY.

## Improvement: Verify submodule pin is forward-only before bump

Condition:

- When bumping a parent gitlink to a new submodule commit

Action:

- Do run `git merge-base --is-ancestor <old> <new>` first. Only bump when exit 0 (strict descendant). Don't bump to a diverged or unrelated commit; that would drop release content.

## Improvement: Leave gitlink bumps to the ticket that owns them

Condition:

- When a push or merge changes a submodule working-tree pointer

Action:

- Do stage only the intended files; leave the parent gitlink unstaged unless the ticket scope is the pin bump. Don't fold a release pin change into an unrelated commit.

## Improvement: Track merge and push steps as tickets

Condition:

- When executing expert-directed merge or push work

Action:

- Do create a task ticket, record plan as comment, advance Open/In Progress/Resolved/Closed, and record results with exact SHAs. Don't execute repo mutations without a ticket.

## Improvement: Rehash mutable candidate at verdict

Condition:
- When isolated candidate changes during review or handoff

Action:
- Do treat prior manifest as historical; rehash manifest, contained files, controls, and frozen inputs at review end. Cite exact current hashes in scoped verdict.

## Improvement: Check next-status role before defect handoff

Condition:
- When defect assignee owns QA expectations but next status assigns Developer

Action:
- Do compare ticket-specific ownership with next-status responsible role before transition. Split QA-authored expectation from Developer-owned fix through explicit tracker route; block on ambiguity.

## Improvement: Keep review controls off canonical evidence

Condition:
- When reviewer runs negative or synthetic controls against frozen candidate

Action:
- Do run controls in isolated copy, then recheck canonical inventory and hashes before QA execution. Never let control output contaminate approved flow manifest.

## Improvement: Trace audit derivatives before assigning correction

Condition:
- When candidate pages change but audit still records accepted old bytes

Action:
- Do ask QA to check every changed page row, URL context, derived count, and whole-tree digest before scoping bug. Keep partial inventory labeled pending; assign separate sequential defect for broader scanner drift.

## Improvement: Check blind reader process boundary

Condition:
- When QA stages a blind reader packet with private expectations and public allowlist declarations

Action:
- Do verify the actual separate reader host enforces the declared task, skill, output and offline boundaries before dispatch. Same-interpreter guards and QA-only canaries prove only that process; keep outer tool activity and per-case technical receipts separate from reader acceptance.

## Improvement: Label divergent Git path counts

Condition:
- When reconciling divergent release and main branches

Action:
- Do label merge-base changed-path counts separately from absolute tree-only paths. Verify both exact blob sets and accepted evidence before claiming content preservation.

## Improvement: Reproduce linked automatic transitions before recovery

Condition:
- When resolving a blocker triggers an unexpected parent status jump

Action:
- Do freeze live status and link edits; reproduce exact question status, active link, child status, and saved prior status in isolated CLI tests. Require those readbacks in independent review before controlled live recovery.

## Improvement: Pin every live tracker writer to merged CLI

Condition:
- When shared checkout tracker code is stale beside a reviewed merged worktree

Action:
- Do require every writer, including routine ticket transitions, to use same audited absolute merged CLI and imported automation hash. Pause concurrent writes during recovery; verify parent status after each child transition.

