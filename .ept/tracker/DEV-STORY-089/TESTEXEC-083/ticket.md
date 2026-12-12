---
id: TESTEXEC-083
type: testexec
title: DEV-STORY-089 testexec connectivity stream and SQL query lifecycle REST contracts
status: In Progress
created: 2026-10-07
updated: 2026-12-12
priority: High
assignee: qa-engineer
reporter: tech-lead
estimated_hours: 10
---

# DEV-STORY-089 testexec

## Owned scope
40 exact operation IDs in .ept/docs/deliverables/development/FEATURE-015-rest-operation-partitions.json; partition hash 748c5a4512f2beb385c5e29bda4079a1331584dd816a80a749b34a3142c60049.
Resources: v2.connectivity.Connection, v2.connectivity.FileImport, v2.connectivity.TableImport, v2.connectivity.VirtualTable, v2.sql_queries.SqlQuery, v2.streams.Dataset, v2.streams.Stream, v2.streams.Subscriber.
Core069 owns structural contracts, full models/errors, service indexes and common patterns. This story owns resource behavior under references/rest/<version>/<service>/<Resource>.md (numbered leaves at most300lines) and reader examples/fixtures examples/rest/089/ inside standalone pal-found-dev. Tests own tests/test_offline_rest_089.py.

## Acceptance criteria
Execute source-derived expectations for every owned operation and isolated connectivity stream and SQL query lifecycle with a fresh role-neutral reader instructed to avoid internet for future semantic attempts. Wait closed TESTCASE and reviewed runnable implementation. Record request/results/errors/local headings and any exercised host denial probe; no live deployment claim from fixtures.
Every operation has locally available signature/HTTP/body/typed inputs/results/nested models/errors/effects/availability/modes and bounded recovery. Every example supplies synthetic or precisely described tenant values, actual SDK call, request/response/error assertions. Use actual asynchronous return signatures, not inferred Awaitable types. Keep source silence explicit with authorized tenant verification; invent no universal scope or idempotency guarantee. Independently reconcile full model/error closure;3242 is not a cap. Owned capability workflow covers exact resources in this partition: identity/access and supported reads/mutations, version-specific availability, finite iteration, transport lifetimes, denied operations and uncertain-write effect reconciliation. v2 Ontology079/081/083 share a namespace but own disjoint resources and never change central service indexes. Schema/interface contracts differ from object/set/scenario/transaction and Action/Query/attachment/time-series behavior. Function085 owns platform Function/Query/value-type versions; connectivity089 distinguishes source connection, stream record delivery and asynchronous SQL result lifecycle. Media/widget091 covers actual binary/media identities, supported transformations, development settings and published-release effects; resource copy/move and platform publication remain legitimate capability operations.

## Related documentation
BA-DES-015/SA-DES-014 revision2 and closed owner approvals QUESTION179/182. Indexed FEATURE-015-rest-authoring-contract.md and exact partition JSON. Primary SDK1.101.0 commit168d51910570b6966afa2320333ab36f6a3f7ccf/OpenAPI1.1697.0. Supplement SDK silence with relevant official API references while authoring. Preserve351 CLI operations and other authors, Apache2.0 copyright/license/NOTICE. No installation/copy/internal reader links. Final independent REST acceptance093, GitHub-only integrated publication070.

## Estimate and readiness
10 contributor hours; total72h candidate8points within80h two-week budget with reviewer/QA slots. Firstthree operation/example/constraint fixtures measured before scaling; split exact exclusive IDs if capacity exceeded. No implementation before DESIGNClosed, independent lead reviews and parentDevelopmentDoD. No infrastructure change; no DEVOPS child because070 owns release.

## Reader acceptance update (2026-12-12)

For future FEATURE-015 independent reader attempts, apply the Project Owner direction in FEATURE-015 comment `20261212-160836-@project-manager` and the reviewed successor procedure from WORK-019 when approved. Give a fresh role-neutral reader only the assigned task and skill materials plus its existing knowledge. Instruct it to avoid internet access and to stop with specific, actionable questions when a required fact or prerequisite is missing. Do not supply authoring history, prior answers or private scoring criteria.

The completed task and its observable code, configuration, decisions, checks, results and recovery are the primary acceptance evidence. A useful blocked-task question identifies a possible missing Palantir-specific guidance or access prerequisite; QA verifies that gap against the supplied skill and source, and does not count the task as complete. A separate scorer checks frozen expectations. Keep candidate, source, fixture and synthetic-versus-live bindings; preserve prior attempts and scores.

Tool or activity records may corroborate the attempt when available. They are optional, and their absence neither blocks a semantic score nor proves local-only reliance. Do not require a private reasoning trace. A private oracle or prior scorer feedback invalidates reader independence. Observed or disclosed internet use violates the offline trial instruction and prevents offline PASS for that attempt; record task correctness separately and assess any missing local Palantir-specific fact. Missing optional telemetry alone neither fails the trial nor proves non-use. Existing packet-specific host controls and labels remain historical evidence, not automatic criteria for a new attempt. No G2, G5, G7 or formal operation credit follows from this instruction update alone.
