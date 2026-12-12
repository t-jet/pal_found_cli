Subject: Developer scoped pointer and Resolved DoD reconciliation
Created: 2026-12-12T22:18:24
Updated: 2026-12-12T22:18:24
---
## Root cause and fix
- At f1f212a, two DevModeSettingsV2 current behavior_sha256 values retained old guide digest aea38b9e while corrected guide blob was c4f9e429. Narrow repair 48fc0bb changed only those current fields; BUG-SUB-126 then reanchored both to new guide SHA 5bcfd1a5 at 8268c32. Integrated 17c7f1d and 26489cd preserve same guide/register bytes. Independent Tech Lead 20261212-221605 and QA 220223 checked both pointers, examples, exact eight-row delta and historical preservation.
## Regression and boundary
- At clean 26489cd, unchanged candidate asset verifier accepts both Widget rows and three Git assets; old f1f rows fail with Changed candidate asset. Focused Widget pytest: 107 passed, 823 deselected; fake transport set-manifest example passed request/result/eight errors. Warnings observed, none suppressed. No live tenant/network action.
- Fresh candidate-specific reader and independent Architect score review BUG-SUB-126 221151/221032 give 12/12 PASS_SCOPED. Historical f1f 4/6 FAIL_SCOPED retained. Current pointers are eligible for DEV-065/TESTEXEC-065 only with separate formal evidence; no retroactive or G7 credit.
## DoD
- Indexed REST authoring contract, design and tracker reviews studied. No unresolved QUESTION; five links registered, including outgoing LINK-02657 to TESTEXEC-065. Report 0.05 hour for this focused reconciliation only; unknown earlier work excluded. Scoped developer fix and regression meet Resolved DoD. QA owns terminal closure and blocker-link removal.
