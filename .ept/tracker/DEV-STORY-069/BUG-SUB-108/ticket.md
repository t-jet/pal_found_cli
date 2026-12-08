---
id: BUG-SUB-108
type: bug_subtask
title: Current REST renderer regresses widget dev-manifest local source link
status: Closed
created: 2026-12-05
updated: 2026-12-05
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.17
---

# BUG-SUB-108: Current REST renderer regresses widget dev-manifest local source link

## Description

## Severity and candidate
High local navigation regression on candidate `cff3c64a3e42bad67c8239a324c2dcfde71e7e7e` (parent 540d2ea), SDK 1.101.0. DEV-STORY-069 owns shared renderer, generated contracts and focused catalog tests. BUG-SUB-059/057 are Closed after isolated reviewed fix, but that fix was not integrated into this current branch.
## Reproduce
1. Inspect `scripts/offline_rest_catalog.py:410`: `github.com/palantir/osdk-ts` maps to `references/widgets/lifecycle.md`.
2. Inspect `.agents/skills/pal-found-dev/references/rest/contracts/v2/widgets/DevModeSettingsV2/set_widget_set_manifest.md` SHA-256 `ecb991dfee35a1b22e2276aeca3c971b310355c80c51284bc5e4300e1e8c136a`: purpose and local background both link `widgets/lifecycle.md` as source for dev-mode manifest types.
3. Follow that page: it describes published widget packaging, not nested dev-mode manifest fields. The Domain091 guide at cff3 SHA-256 `f79babd5682665cf520f828fbee8841c550758bd9a87aa82210d588c484694d0` now contains local nested fields but generated contract does not point there.
## Expected
Port reviewed BUG-SUB-059 commit `7922def2f4e1ccd35b31980b68afd0fd2cdda54f` semantics into current renderer, regenerate the affected contract and add/preserve focused regression test. Both contract links must target local `references/rest/v2/widgets/DevModeSettingsV2.md`; generated output must remain deterministic, with Private Beta and typing.Any limits. Rebind audit and local reader evidence to exact current candidate. Independent QA and Tech Lead review required.
## Actual
Current candidate retains two wrong generated links. Copying corrected contract bytes alone is insufficient because renderer regeneration would restore the defect. Reviewed historical contract SHA-256 `28f96f36a666bdd380f0d6313bfc6b6dd64782ff97698a7e52c2a7ed6e740428` and renderer/test files are absent from this ancestry. No tenant call or credentials used.
## References
BUG-SUB-059 and BUG-SUB-057 closed historical fix; BUG-SUB-107 current nested semantics; BUG-SUB-106 current URL audit; TESTEXEC-072 release consumer.

## Acceptance Criteria

- [x] Renderer and generated contract route both widget dev-manifest source links to local DevModeSettingsV2 guidance.
- [x] Two SDK 1.101.0 seeded renders match and retain 425 operation IDs; baseline comparison changes only widget contract.
- [x] Focused regression, adjacent catalog test, Ruff and diff checks pass.
- [x] Independent Tech Lead and QA scoped review of commit 41fcceab on current cc1 candidate; final combined source, audit and reader rebind remain with BUG-SUB-107, BUG-SUB-106 and TESTEXEC-072.

## Related Documentation

SA-DES-014 rest-and-sources section 2.2; DEV-STORY-069; BUG-SUB-059; BUG-SUB-107; BUG-SUB-106.

## Notes

Isolated correction 41fcceab9c6b132601c299e00c03db911aa021ac awaits integrated candidate review; source and reader gates remain separate.
