Subject: Integration correction, Core069 handoff and review boundary
Created: 2026-12-05T15:32:44
Updated: 2026-12-05T15:34:24
---
## Integration correction, 2026-12-05

The initial isolated 328b874 on old local main 70494ee was a diagnostic draft. It is superseded and must not be cherry-picked: exact integration base a648a7b already contains byte-identical reviewed-stage Resource.restore.py, Resource.md, ThirdPartyApplication.md and Version.md, plus a stronger 213-line restore test. Their four Git blobs match stage 55926d6 exactly. The final scoped commit 0f11e80f79ca8edcc410ba6218bdaff819aba2de descends from a648a7b and changes only Folder.md and Project.md, restoring their exact stage blobs and operation headings. Worktree .ept/tmp/bug110_rest073_integration is clean.

SDK 1.101.0 focused REST073 restore and semantics tests: 45 passed. Restore fixture serialized request, decoded result and three declared errors passed. git diff --check passed. Source model inspection found ThirdPartyApplication fields {rid} and Version fields {version}. Active-resource server behavior remains UNCERTAIN under Q232/Q234; existing guidance observes NOT_TRASHED before a write without claiming a server no-op. A separate broad documented-examples test on the old draft could not initialize unrelated CLI parser because system Python lacks toon_format; no broad-suite PASS claimed.

## Core069 handoff

Four generated contracts belong DEV-STORY-069, not this content commit. The Core owner should restore reviewed purpose for LogFile.content (log_file_id, organization_rid, bounded streaming), ResourceRole.add/remove (role/principal meaning and readback), and Resource.restore SDK source disagreement plus link to bounded Resource state checks. Stage 55926d6 supplies exact proposed prose. BUG111 owns generated correction and renderer reconciliation.

## Review and OWASP check

Architect Q233 requires direct source/semantic review of 32 IDs: 29 on six behavior/example paths and three extra contract IDs. For 16 other IDs, compare exact behavior, contract, example, model/error, SDK source and cited dependency hashes against historical stage. Changed shared facts expand direct review. QA TESTEXEC064 must rerun final immutable candidate: 48 operation cases, 445 annex rows, D01-D03, 868 traces and six dimensions. No formal QA or register change here. OWASP self-review: no secrets, network addition, access-control bypass, arbitrary RID/path substitution or blind replay introduced. Existing restore fixture propagates other SDK errors. Independent source and Tech Lead review remains required.
