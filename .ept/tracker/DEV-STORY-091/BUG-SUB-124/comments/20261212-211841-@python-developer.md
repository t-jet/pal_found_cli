Subject: Developer reproduction and scoped fix plan
Created: 2026-12-12T21:18:41
Updated: 2026-12-12T21:18:41
---
## Reproduction and root cause

At skills commit 98c8bc6289009b0353753af6f8a8ebe33f36765c, DevModeSettingsV2.md lines 57-63 attribute optional write constraints to authorizations discovered from project resources. Pinned osdk-ts 6b9b2c0 getWidgetSetInputSpec.ts:70-74 copies only read and requiredRead; ResourcesJson.ts:17-24 accepts those two fields. manifest.ts:139-151 defines a broader type that also permits write. Guide conflates the broader type with this Vite producer. Static documentation defect; no application log or tenant execution exists.

## Plan

Edit only the shared guide paragraph in an isolated worktree. State Vite-derived read and requiredRead fields and separately note general manifest write capability, with pinned source links. Preserve Private Beta, SDK Any, examples and other guidance. Check exact diff, source pointers, and focused guide gates; send exact bytes to independent Architect or Tech Lead review before QA current-candidate reader work.
