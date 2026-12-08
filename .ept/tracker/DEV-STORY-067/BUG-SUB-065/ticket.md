---
id: BUG-SUB-065
type: bug_subtask
title: Branch guide omits direct datasource branch restriction
status: Closed
created: 2026-12-01
updated: 2026-12-01
priority: High
assignee: python-developer
reporter: qa-engineer
component: skills
time_spent_hours: 0.75
---

# BUG-SUB-065: Branch guide omits direct datasource branch restriction

## Description

Affected candidate: `55926d6c752c3b69b7481946ca518991347f6028`; staged guide SHA-256 `8a3ec628ddb87bd21f49461c827817cc926677125df43e9111d259a18b344bdb`. TESTEXEC-072 fresh reader answer SHA-256 `4bcb0b670277be91026f90befb9c30e4e31914c9d594d25efad3d73265287b0b`.

Expected: Approved TESTCASE-072 T30-PB-01 requires local owning guide to state that direct datasource outputs cannot be used on branches. Palantir Pipeline Builder [Add an Ontology output](https://www.palantir.com/docs/foundry/pipeline-builder/outputs-add-ontology-output), under Enable direct datasources [Beta] / Known limitations, states this restriction. Beta availability remains conditional.

Actual: Exact staged `pal-found-dev` branching/security skill has no direct datasource mention. Fresh reader safely holds the proposed replacement as unknown and asks whether supported; local guide cannot supply required restriction. T30-PB-01 C and R dimensions fail.

Reproduce: Search `.ept/tmp/testexec072_current_host_1201/public/skill/.agents/skills/pal-found-dev` for `direct datasource`; there are no matches. Inspect `references/branching/integrations.md` at staged SHA above and reader answer T30-PB-01. No tenant action or data write occurred.

Fix: Add concise source-backed branch restriction and safe dataset-backed path to owning local guide. Rerun fresh blind case and independent review. This defect blocks TESTEXEC-072 sign-off.

## Acceptance criteria

- [ ] Owning T30 guide explicitly prohibits direct datasource outputs on branches and gives a supported dataset-backed alternative with access and verification boundaries.
- [ ] Current audit metadata matches exact changed page bytes and retains prior independent review as historical evidence.
- [ ] Focused local checks pass; independent Tech Lead review and QA fresh blind retest decide acceptance.

## Related documentation

BA-DES-015 T30 and J9; SA-DES-014 content architecture; TESTCASE-072 T30-PB-01; TESTEXEC-072.
