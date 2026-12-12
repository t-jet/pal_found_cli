Subject: Scoped Widget shape candidate and focused checks
Created: 2026-12-12T21:46:56
Updated: 2026-12-12T21:46:56
---
## Candidate, 2026-12-12

Isolated skills commit 8268c327b07f90c549602f81adefb06ce3e17ec7, descendant of independently reviewed BUG-SUB-125 commit 48fc0bb2d988f7bc1cbd1519bcf999289b46e9b1. Changed only shared guide .agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md and maintainer/rest-domain-authoring-register.json. Guide SHA-256 5bcfd1a51452e2b738b3778153c85e50d6deb7e5db7af4f003865a5dda57f9ba; register SHA-256 682b25ebe2ac48fd75ba4834f021da1d9bfcfdf4b4574add360865623f38c495.

Guide now states devSettings.inputSpec.discovered.authorizations and shows a parseable nonempty synthetic read/requiredRead JSON fragment under discovered. Vite read/requiredRead attribution, broader optional write from another producer, Private Beta, SDK Any, both operation IDs, and the unchanged set-manifest/enable examples remain. Source pins: osdk-ts 6b9b2c0 manifest.ts lines 112-151 and getWidgetSetInputSpec.ts lines 26-39, 62-75. This addresses local shape; it does not prove why the frozen reader erred.

## Checks

- Candidate asset verifier accepted three unique current guide/example assets for v2.widgets.DevModeSettingsV2.enable and v2.widgets.DevModeSettingsV2.set_widget_set_manifest.
- JSON fragment parsed; discovered.authorizations.read and requiredRead were nonempty, and write was absent from the Vite fragment.
- Compared 48fc register with 8268: exactly two Widget rows changed, behavior_sha256 only; all 423 other operation rows, example/source fields, top-level metadata and historical evidence stayed byte-equivalent.
- Negative control with stale 48fc rows against 8268 rejected Changed candidate asset: shared Widget guide. CRLF-aware git diff --check passed; worktree clean.
- python -m pytest -q tests/test_offline_rest_091.py could not collect: ModuleNotFoundError: No module named httpx in this Python environment. No live tenant test or reader score claimed.

Independent Tech Lead/Architect source and exact-diff review, QA fresh role-neutral reader/scorer, and coherent formal release integration remain pending. Preserve f1f set-manifest 4/6 FAIL_SCOPED and historical TESTEXEC-084; no G7/formal promotion.
