Subject: Developer reproduction and renderer root cause
Created: 2026-11-30T19:37:01
Updated: 2026-11-30T19:37:01
---
## Reproduction
At clean si5 06a1303, contract SHA ecb991df links the SDK osdk-ts source phrase to `references/widgets/lifecycle.md` SHA 00eac073. That target covers published Widget Set packaging and lacks dev-mode manifestVersion, devSettings, baseHref and inputSpec. Existing `references/rest/v2/widgets/DevModeSettingsV2.md` explains these fields and the Private Beta boundary.
## Root cause and plan
`scripts/offline_rest_catalog.py` maps `github.com/palantir/osdk-ts` to widgets/lifecycle.md and substitutes `local widget development reference`; its generated background note repeats the wrong target. Correct the generator mapping/label and generated contract to the existing DevModeSettingsV2 guide, then run focused renderer/navigation checks. Preserve historical QA hashes and request exact new-page QA rebind. DESIGN-084 assigns structural contracts to Core069, so file edits await a recorded ownership ruling from the manager and Tech Lead.
