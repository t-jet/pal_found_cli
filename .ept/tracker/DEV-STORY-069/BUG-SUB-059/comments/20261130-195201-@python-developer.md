Subject: Core widget source correction ready for independent review
Created: 2026-11-30T19:52:01
Updated: 2026-11-30T19:52:01
---
## Change
Commit `7922def2f4e1ccd35b31980b68afd0fd2cdda54f` on isolated `codex/feature015-bug059-core-widget-link`, parent `06a1303`, changes only `scripts/offline_rest_catalog.py`, generated `set_widget_set_manifest.md`, and `tests/test_offline_rest_catalog.py`. Renderer now cites the local DevModeSettingsV2 guide for manifest fields and validation; it no longer claims the published-widget lifecycle page contains widget API types. Private Beta stage and `manifest: typing.Any` remain. Contract SHA-256 is `28f96f36a666bdd380f0d6313bfc6b6dd64782ff97698a7e52c2a7ed6e740428`.
## Verification
Two independent seeded renders from exact SDK 1.101.0 commit `168d51910570b6966afa2320333ab36f6a3f7ccf` each produced 425 operations and 3,251 symbols. Both changed the same widget contract, plus only model review-status resets; the two render outputs were byte-identical. Unrelated generated skill contracts and the 425-operation register stayed unchanged. Committed contract content equals render output after line-ending normalization of two added lines for plain `git diff --check`; historical QA evidence was not edited and needs current-page rebind. Catalog tests: 16 passed. Domain 091 and skill gate tests: 960 passed. Ruff, compile, commit diff check and clean worktree passed.
## Security self-review
OWASP Top-10 check: fixed source phrase only; no new request input, network call, credential, access-control path, executable output, or dependency. Link target remains inside standalone skill. No live tenant call. Independent code review and QA semantic/link retest remain before closure; BUG-SUB-057 depends on this fix.
