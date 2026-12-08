Subject: Developer reproduction, ownership and fix plan
Created: 2026-11-30T19:40:39
Updated: 2026-11-30T19:40:39
---
## Evidence
At clean si5 `06a1303`, `scripts/offline_rest_catalog.py` maps `github.com/palantir/osdk-ts` to `references/widgets/lifecycle.md` and emits `local widget development reference`. `rg` found one generated contract with this label and one repeated local-background note. Contract SHA `ecb991df...e8c136a` points to lifecycle SHA `00eac073...c702dd`, which lacks the dev-mode fields; `references/rest/v2/widgets/DevModeSettingsV2.md` states `manifestVersion`, `devSettings`, `baseHref` and optional `inputSpec`, with Private Beta and `manifest: typing.Any` limits. Reproduction commands exited 0.
## Plan
Under Tech Lead ownership ruling BUG-SUB-057 `20261130-193731`, Core069 owns generator and generated contract. Change source mapping and label, regenerate exact contract, prove two seeded renders match, compare unrelated contract bytes and 425 IDs, run focused regression and link tests, then commit isolated successor. Preserve QA fixtures and old formal evidence; independent review and QA rebind follow. No live tenant call or credential.
