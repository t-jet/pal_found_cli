Subject: Reproduction, root cause, and narrow fix plan
Created: 2026-12-12T21:44:48
Updated: 2026-12-12T21:44:48
---
## Reproduction and root cause

At skills commit 48fc0bb2 (parent f1f212a), the shared Widget guide names devSettings.inputSpec.discovered and authorizations separately. The offline SDK fixture has discovered.sdks only. Thus an offline reader has no local nonempty example that places authorizations under discovered. Pinned osdk-ts manifest.ts lines 112-151 defines discovered.authorizations and getWidgetSetInputSpec.ts lines 26-39 returns that nesting. Expected: exact path plus synthetic read/requiredRead shape. Actual: implicit prose and no local nonempty authorization shape. The preserved f1f reader scored set-manifest 4/6 FAIL_SCOPED; guide causality remains unproven. Environment: SDK 1.101.0, pinned osdk-ts 6b9b2c0, static offline guide and fake-transport fixture. Application logs do not apply to a documentation shape defect; frozen reader answer and score are cited in TESTEXEC-065 20261212-214131-@qa-engineer.

## Fix plan

Add exact devSettings.inputSpec.discovered.authorizations path and a small source-backed synthetic JSON fragment in the shared guide. Retain the separate broader optional write capability and unchanged fixture. Run focused local checks; bind exact diff, hash and both operation IDs. Send immutable candidate for independent source/technical and QA review. Keep formal and G7 held.
