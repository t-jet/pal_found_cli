---
id: TESTEXEC-072
type: testexec
title: 'DEV-STORY-067: Execute offline Branching and security acceptance'
status: In Progress
created: 2026-10-07
updated: 2026-12-12
priority: High
assignee: qa-engineer
reporter: tech-lead
estimated_hours: 10
---

# Execute offline Branching and security acceptance

## Scope and acceptance

Evaluate every owned topic and source-exact example in standalone skill with a fresh role-neutral reader instructed to avoid internet; log actual outputs, decisions and failures. Record network or host probes when exercised or claimed. Existing general knowledge may aid reasoning; essential Palantir-specific gaps need local guidance or actionable questions.

Approved indexed BA-DES-015 and SA-DES-014 revision2, architecture parts and customer source map analyzed. T26..T33: references/branching/**; references/security/**; examples/branching/**; coordinate branch/security navigation into applications-branching-security.md with066 owner. Official Git/repository branching, dataset fallback/build resolution, Global Branches creation/synchronization/rebase/merge and scope; current/legacy resource permissions, organizations/markings and platform security sources. J9 source-derived decisions: identify Git code branch versus dataset history versus Global Branch context; resolved fallback and supported resources; sync/rebase/merge conflict requires explicit supported operation and verification of effective code/data/resource versions; missing/restricted identities cannot inherit admin success; organization and marking constraints are separate from project access. Do not claim Global Branch is universally supported or that a Git merge merges datasets. Consume Ontology authorization064, repository release/transaction062, app identity066; own branch/security meanings and bounded recovery. Each topic has six prescribed headings carrying seven elements and <=300 lines per leaf. All essential knowledge/assets local; no installation/copy/internal reader links. Frozen061 navigation enables authoring without claiming final audit complete. Scope 55 hours/5 points fits one contributor sprint plus independent review slots; measure actual effort and split unknown additional source scope before exceeding budget. Shared overview additions coordinated with owner062 or064. No infrastructure DEVOPS task; final GitHub delivery070. Source-derived expected decisions frozen here before content; formal TESTCASE starts only after runnable implementation. Registered contributor resources available; no unresolved clarification. No implementation until DESIGN Closed and story Development.

## Estimate and responsibility

10 contributor hours. Assignee qa-engineer. Preserve edits from other contributors.

## Reader acceptance update (2026-12-12)

For future FEATURE-015 independent reader attempts, apply the Project Owner direction in FEATURE-015 comment `20261212-160836-@project-manager` and the reviewed successor procedure from WORK-019 when approved. Give a fresh role-neutral reader only the assigned task and skill materials plus its existing knowledge. Instruct it to avoid internet access and to stop with specific, actionable questions when a required fact or prerequisite is missing. Do not supply authoring history, prior answers or private scoring criteria.

The completed task and its observable code, configuration, decisions, checks, results and recovery are the primary acceptance evidence. A useful blocked-task question identifies a possible missing Palantir-specific guidance or access prerequisite; QA verifies that gap against the supplied skill and source, and does not count the task as complete. A separate scorer checks frozen expectations. Keep candidate, source, fixture and synthetic-versus-live bindings; preserve prior attempts and scores.

Tool or activity records may corroborate the attempt when available. They are optional, and their absence neither blocks a semantic score nor proves local-only reliance. Do not require a private reasoning trace. A private oracle or prior scorer feedback invalidates reader independence. Observed or disclosed internet use violates the offline trial instruction and prevents offline PASS for that attempt; record task correctness separately and assess any missing local Palantir-specific fact. Missing optional telemetry alone neither fails the trial nor proves non-use. Existing packet-specific host controls and labels remain historical evidence, not automatic criteria for a new attempt. No G2, G5, G7 or formal operation credit follows from this instruction update alone.
