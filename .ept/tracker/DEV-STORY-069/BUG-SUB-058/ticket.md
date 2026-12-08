---
id: BUG-SUB-058
type: bug_subtask
title: REST ComputeSeconds model describes work unit as elapsed compute time
status: Closed
created: 2026-11-30
updated: 2026-11-30
priority: Medium
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.2
---

# BUG-SUB-058: REST ComputeSeconds model describes work unit as elapsed compute time

## Description

## Defect

Severity: Medium. Affected candidate: `b9beea7f9840e04d80601649e30a0a8b8ecf3c92`; current integrated si5 distributed tree is byte-identical. SDK `foundry-platform-sdk==1.101.0`, source commit `168d51910570b6966afa2320333ab36f6a3f7ccf`. QA reference: TESTCASE-065 independent semantic partition 2, model `foundry_sdk.v2.core.models.ComputeSeconds`.

## Reproduce

1. Read `.agents/skills/pal-found-dev/references/rest/models/v2/core/models/ComputeSeconds.md`, SHA-256 `06547094501366322d25aad1c87a323609f6d702918c754e443507790ad61ecb`.
2. Its first sentence says compute seconds measure consumed compute time. Compare the exact SDK alias `ComputeSeconds: typing_extensions.TypeAlias = float`, which supplies no time semantics.
3. Read official Palantir [Resource Management usage types](https://www.palantir.com/docs/foundry/resource-management/usage-types), local HTML snapshot `.ept/tmp/qa065_usage_types.html` SHA-256 `c1a9fd69f4358cb525611b643e7f15759e23043d713816af237bbdfec843f147`. The source defines a compute-second as a unit of work, explicitly not a measurement of time.

## Expected and actual

Expected: common SDK model guidance states the source-backed unit meaning, distinguishing work usage from elapsed seconds. DEV-STORY-069 requires readable local model meaning and source fidelity for complete transitive closure.

Actual: the page says the alias measures consumed compute time. This can make a reader treat an Ontology API `computeUsage` value as elapsed duration. The alias itself is only `float`; its semantics must come from the official usage contract.

## Fix and QA check

Developer corrects only the authored meaning sentence and keeps SDK definition/license unchanged. QA checks source meaning, exact page/consumer continuity and the independent per-file review. No live tenant call or credential was involved.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
