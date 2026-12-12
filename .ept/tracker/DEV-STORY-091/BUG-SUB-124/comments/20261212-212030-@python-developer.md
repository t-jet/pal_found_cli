Subject: Scoped guide fix ready for independent source review
Created: 2026-12-12T21:20:30
Updated: 2026-12-12T21:20:30
---
## Developer result, 2026-12-12

Isolated skills commit f1f212a1a22a3611e438ea1abc252e4452367ee9 (parent 98c8bc6289009b0353753af6f8a8ebe33f36765c) changes only .agents/skills/pal-found-dev/references/rest/v2/widgets/DevModeSettingsV2.md. New page SHA-256 C4F9E429715D1631160EF37817427AD579AF7AEB4E4B93705FB792759EAC0E81; old SHA-256 9AC543BC0A6E2F3BD8E6F39B211CAE34C4088FD9115BAE6178B9CB8A5951B539. The corrected paragraph says pinned Vite discovery copies read and requiredRead from resources.json; broader manifest type separately permits optional write. It cites pinned getWidgetSetInputSpec.ts:62-75 and manifest.ts:139-151. Both v2.widgets.DevModeSettingsV2.enable and v2.widgets.DevModeSettingsV2.set_widget_set_manifest share this page. Private Beta, SDK Any, examples and other guidance remain unchanged.

## Checks and boundaries

python -m pytest tests/test_offline_rest_catalog.py tests/test_offline_skill_gate.py -q: 14 passed. Commit diff check passed; worktree clean; page 88 lines. Static prose correction has no executable security path, credentials or network behavior; OWASP Top-10 self-review found no new code or exposure. No tenant action or fresh QA reader result claimed. Independent Architect or Tech Lead must source-review exact page bytes, then QA recheck current candidate pointers and fresh reader/scorer evidence before this bug and TESTEXEC-065 can close.
