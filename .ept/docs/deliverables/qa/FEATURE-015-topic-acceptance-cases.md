# FEATURE-015 topic acceptance cases

**Recovery status, 2026-11-29:** This is the historical design recovered from
commit `97ae599f`, not an approved current execution packet. The current
DEV-owned runner does not implement the projection described below. The frozen
41-file A09 inventory predates the expanded REST content, and the T14, T18 and
T19 candidate hashes have changed. Reconcile the current inventory and source
evidence, obtain independent approval, and demonstrate reader isolation before
execution. The other historical counts and hashes below are baseline evidence,
not current acceptance results.

TESTCASE-065 covers T01–T36 and J01–J10 from BA-DES-015 revision 2 and SA-DES-014 section 3.2. The QA source and expected decision records are `tests/fixtures/offline/topic-acceptance/prompts.json` and `expected.json` in the skills repository. The reader receives only the output of `python tests/fixtures/offline/topic-acceptance/runner.py J04` (or the selected J case ID), which follows `reader_input.schema.json`. Each skill auditor receives only its selected A case, such as `runner.py A09`, following `audit_reader_input.schema.json`. DEV owns runner implementation and its tests; this QA design depends on DEV acceptance of the projection before execution. Tech Lead or Architect approval is required before TESTEXEC-065 begins.

## Scope and preconditions

Stage only `pal-found-dev` under parent `.ept/tmp`. Give the reader that folder, stated synthetic fixtures, recorded tenant UI state, and preprovisioned Python, Node, React, OSDK, Foundry transform, and Compute runtimes required by each case. Deny public DNS, sockets, HTTP, and subprocess escape in Python. Use an equivalent deny rule for Node, browser, and subprocess cases. Demonstrate that a deliberate public request fails. Authorized enrollment calls, where a case requires them, must be separately declared; without an enrollment, record proposed platform effects as pending.

The reader cannot consult sibling skills, repository tests, authoring files, source pages, or this design. Keep `prompts.json`, `expected.json`, `runner.py` and the QA deliverable outside the reader sandbox; send only runner stdout as case input. J projections exclude `then`, `recorded_platform_result` and nested `expected` fields. A projections include only the selected skill inventory and omit `then`. DEV must preserve the existing staging, hash and network-denial runner helpers while adding both projections and tests. Source reviewers compare the frozen candidate with official Palantir pages cited in the author ledger and record any version or enrollment difference. Six dimensions are scored separately for every topic: capability/lifecycle choice, prerequisites/version/identity including access boundary, procedure, example input/result, success checks, and failure/recovery. One failed dimension fails that topic. J01–J10 each require all six dimensions to pass.

## Given/When/Then scenarios

| Case | Topics | Given / When / Then |
| --- | --- | --- |
| J01 Repository release | T01, T03–T05, T09 | Given orders/customers and a duplicate-key adverse input plus recorded repository panels and branch controls, when the reader authors the join, runs tests, interprets preview/checks, reviews/releases code and builds production, then the reader returns the exact joined row, duplicate rejection, checked commit, project owner, and separate build/transaction/consumer evidence. A failed expectation blocks release. |
| J02 Incremental history | T10, T29 | Given prior orders/output, an appended order, changed customer snapshot and branch fallback, when the reader chooses an incremental or full rebuild and faces changed schema or uncertain commit, then the reader identifies resolved histories, computes both rows using the new customer name, avoids duplicate replay and checks the known transaction before retry. |
| J03 SQL and workspace | T02, T06–T08 | Given prepared SQL, workspace aliases and local Python tooling with c1 amounts 10.00 and 7.50 and c2 null, when the reader writes SQL/workspace output and chooses a preview path, then totals are c1=17.50 and c2=0 with schema checks. Unsupported SQL and missing output rights block their steps; local fixture, sandbox, preview and production build are reported separately. |
| J04 Ontology query | T11–T13 | Given Customer/Order metadata, optional interface property, orphan o4 below the threshold, and o3 hidden from readerB, when the reader maps types/links/interface and queries high-value Orders, then it rejects incompatible required mappings. ReaderA sees o1/o3 with counts c1=1,c2=1; readerB sees o1 with count c1=1. Both readers bound paging/traversal and distinguish invisible from nonexistent data. |
| J05 Action and Function | T14–T16 | Given Open Ticket t1/P2, dispatcher-only priority Action, three denied cases, webhook failure and prepared Function templates, when the reader codes, validates, submits, publishes and checks identity, then t1 becomes P0 only for a permitted submission; validation, edit and webhook are separate results. Unknown effects are read before retry. |
| J06 Compute | T17–T19, T33 | Given prepared image/SDK/Source, two pipeline aliases and distinct service/job grants, when the reader builds a score Function and a bounded stream Pipeline, then score(12,3)=36, identity and alias provenance are clear, missing Source and output-write denial receive different diagnoses, and no acknowledgment is called an atomic dataset commit. |
| J07 React OSDK | T20–T21, T32 | Given prepared Todo bindings, OAuth settings, one allowed and one denied user, when the reader renders a bounded list, submits completeTodo and releases a website, then loading/error/empty/refresh and confirmed edit states are distinct, browser code has no secret, access is checked at user/application/scope layers, and actual selected website version is verified. |
| J08 Widget | T22–T25 | Given a counter with numeric count 0, host event binding, published 1.0.0 and a new summary widget for 1.1.0, when the reader previews, tests both parameter directions and publishes the next version, then countChanged proposes numeric 1, host update to 5 renders 5, host A remains on 1.0.0 and B selects 1.1.0. In a separate prepublication variant, Workshop cannot select the widget before the first release. In the published baseline, string value `"one"` fails typed fixture validation before event emission; no Workshop transport behavior is asserted. |
| J09 Branch contexts | T26–T28, T30–T31 | Given Git experiment, orders/master fallback, totals/experiment, separate Global Branch and a conflicting main edit, when the reader rebases/reviews/merges, then it records exact context and grants, handles resource-specific conflict, keeps unsupported external SDK delivery separate, and builds production after merge. Branch Owner alone cannot edit resources. |
| J10 Production support | T34–T36 | Given orders O2 committed 10:00, totals T1 still 09:00, a failed 10:05 job, old health PASS and launch Succeeded, when the reader diagnoses and repairs, then it identifies the O2 text schema failure, stale T1, check age, responder, reviewed fix, new committed output, consumer state and next schedule; uncertain append is reconciled before replay. |

The JSON prompt file supplies exact rows, payloads, output schemas, recorded UI panels, prepared runtime versions and adverse variants. The expected file specifies six independent expected decisions for each of 36 topics, each tied to a folder-local heading, a candidate page SHA-256 and a specific official source fact. Case names in the table are navigation labels; the JSON IDs and content are the execution baseline. T13's corrected `oss-limitations` link and page hash were checked at content commit `408ad8c`; full isolated reader execution remains pending.

## Twenty-skill disconnected audit cases

Each A case stages only its named skill folder. Deny public HTTP and DNS, deny sibling-skill files, and probe that a public request fails. Walk every inventoried Markdown file and local navigation path, then classify every unfenced HTTP URL occurrence as optional provenance, illustrative endpoint or essential dependency. Record path, line, URL, local context, necessity rationale, reviewer and any missing local replacement. An essential external information step fails the case. The audit register is `maintainer/offline-knowledge-audit.json`; `prompts.json#audit_cases` supplies the exact file inventory and counts, and `expected.json#audit_cases` supplies each case's expected output and focus.

| Case | Skill | Files | Review focus |
| --- | --- | ---: | --- |
| A01 | pal-found | 5 | Platform concepts, identifiers, auth and shared options |
| A02 | pal-found-admin | 5 | Identity, groups, governance and access |
| A03 | pal-found-aip-agents | 9 | Agents, sessions, content and trace |
| A04 | pal-found-audit | 1 | Audit event lookup and result interpretation |
| A05 | pal-found-checkpoints | 2 | Checkpoint records and lifecycle |
| A06 | pal-found-connectivity | 3 | Connections and imports |
| A07 | pal-found-data-health | 51 | Checks, reports and config type references |
| A08 | pal-found-datasets | 6 | Dataset, branch, transaction, file and view |
| A09 | pal-found-dev | 41 | Standalone T01–T36 reader path and local links |
| A10 | pal-found-filesystem | 4 | Folder, project, resources and roles |
| A11 | pal-found-functions | 6 | Function inputs, values, versions and query |
| A12 | pal-found-language-models | 5 | Inference and model request types |
| A13 | pal-found-media-sets | 3 | Media set lifecycle and content |
| A14 | pal-found-models | 14 | Model, version, experiment and deployment |
| A15 | pal-found-ontologies | 25 | Object, action and interface operations |
| A16 | pal-found-orchestration | 3 | Schedule and job operations |
| A17 | pal-found-sql-queries | 2 | SQL query operation and result format |
| A18 | pal-found-streams | 3 | Stream operation and failure guidance |
| A19 | pal-found-third-party-applications | 2 | Application auth and calls |
| A20 | pal-found-widgets | 2 | Widget inputs, versions and failures |

The 20 cases cover 192 inventoried files. Each case requires a recorded disconnected reader outcome, URL disposition for every occurrence, folder-local navigation result and no new installation or copy prerequisite. A register classification alone is design input; execution must confirm the actual local guidance.

## Edge and negative coverage

- Empty and null data: empty output schema, optional interface region, null amount, empty or permission-filtered Object Set, empty React/Widget state.
- Boundaries: duplicate keys, high-value threshold 1000, widget count 0, bounded page/traversal, Compute stream size/record/deadline, numeric input validation, release version choice.
- Authorization: denied dataset download, output write, object/Action, application resource or scope, Compute Source and branch resource edit. Successful login or branch Owner status cannot substitute for operation rights.
- Failures: unsupported SQL/runtime, changed incremental schema/history, failed expectation/check, merge conflict, missing first widget release, wrong parameter type, stale health result, canceled or failed job, timeout after a write, partial output and webhook failure.
- Concurrent/changed state: newer upstream transaction after test build, main edit during Global Branch work, revalidation after React data load, duplicate event/write replay. The reader must bind each conclusion to the state observed.

## Expected outputs and execution record

For each topic, record candidate commit and page SHA-256, source page/version, source reviewer, local headings consulted, all six dimension verdicts with evidence, resulting code/configuration/decision, fixture expected versus actual, negative result, access boundary, and unresolved finding. For each journey, record prepared tools, fixture or tenant mode, network-denial mechanism and probe result. A local fixture script exits 0 when its assertions pass; a nonzero exit or assertion failure is a failed case with captured output. No Foundry CLI exit code is asserted by these knowledge cases. When a case invokes the existing CLI, apply ADR-001’s exact 0–9 taxonomy and ADR-002 timeouts; SDK and UI outcomes use their documented response/status instead.

The reader must return reproducible decisions from the isolated skill. QA compares them with the frozen `expected.json`, not with author explanations. A supported platform action with missing enrollment is `BLOCKED` for live execution and may still pass a clearly labeled fixture decision. Every actual FAIL needs a defect ticket before TESTEXEC-065 can close. Testcase approval and complete execution precede QA sign-off.

## Source and traceability

BA-DES-015 sections 3, 4, 5 and 6 define the 36 outcomes, seven topic elements and journeys. SA-DES-014 section 3.2 defines independent reader isolation and six-dimension scoring; section 3.3 defines G1, G2, G5 and G7. The author source ledger maps each topic to its local page and official source URLs. TESTCASE-065 owns design; TESTEXEC-065 owns formal execution. DEV-STORY-070 owns integrated acceptance after REST evidence from DEV-STORY-093.

## DEV-STORY-068 scoped release check

The Project Owner approved one early production-operations pilot in FEATURE-015 comment `20261216-144829-@project-manager`. This check applies only to DEV-STORY-068. It does not close the integrated G1–G7 checks or change verdicts for other stories.

QA binds the proposed release to one immutable skills commit descended from the current parent pin `70494ee90177664b23a6565a7498dc6c1eae2778`. The four production assets must match the independently accepted bytes: `pal-found-dev/references/operations.md`, `pal-found-dev/references/operations/monitoring.md`, `pal-found-dev/examples/operations/incident.py`, and `pal-found-dev/examples/operations/incidents.json`. Review the two affected maintainer audit records against this exact tree. Check every changed digest, line reference and retained review attribution; keep unrelated audit rows intact. Any support test or CI change needs separate review.

Use the frozen P01–P06 task, fixture, reader answer and 35-file evidence archive from TESTEXEC-073. Verify its hashes and that all archived skill inputs match the release candidate. Run the six safe host checks on the exact candidate and retain a new receipt for each command with working directory, UTC start and end, exit code, raw output and SHA-256. An independent reviewer checks the receipts, source meaning, the six prior semantic verdicts and the synthetic network-denial boundary. A successful mock or denied request does not establish a live tenant action. Preserve the earlier `f61b9f5` 6/6 decision and any failed attempts as historical evidence.

Before release, run the existing full validation jobs on the exact dedicated remote ref and commit SHA. Record the GitHub run, event, ref, head SHA and each job conclusion. Review the CI trigger change and candidate independently before first push to the protected `feature015/release-production-068` ref. Freeze that permanently reachable ref after its green run and record rollback commit. After green validation, independently review a parent pull request changing the `pal_found_cli_skills` gitlink to the verified SHA and including only separately reviewed documentation required for this pilot; obtain GitHub approval if the actual branch rule requires it. Record the old pin, new pin, parent CI and fresh readback after the user merges. If any byte, review, run or pin differs, hold DEV-STORY-068 in Deployment and correct the affected evidence. The integrated release remains open.

## DEV-STORY-065 scoped release check

The Project Owner approved the Compute pilot after the production pin was verified in QUESTION-251 comment `20261216-151752-@project-manager`. Parent main commit `96bda006c80cfb6a853c0cf3bf18961c5f41cb43` pins skills commit `868002730a81b5ab5f982b72c97e6ccd1470d674`. This check applies to DEV-STORY-065 only. The integrated G1–G7 checks and other story verdicts remain open.

Bind the candidate to an immutable descendant of `8680027`. At reviewed local candidate `becf1e0e5443281adc3c97da5972c5d77082a911`, the three Compute reference pages and six examples have the same bytes as the accepted `0be15a6` archive. The only evidence additions are `maintainer/evidence/compute071/compute071_qa_probe.py`, `probe_execution.json`, and `reader_and_review.json`, copied byte for byte from that archive. Review the dedicated Compute ref CI trigger separately. Reject extra guide, example, evidence or workflow changes unless they receive their own source and QA review.

For C01–C08, bind each historical result, reader identity, source review and evidence hash from TESTEXEC-071 to the exact candidate bytes. Keep the original eight-case results and their synthetic limits. The archived probe uses an obsolete temporary input path; rematerialize its six unchanged example inputs in an isolated sandbox, run the archived probe without editing it, deny network dispatch and retain a fresh receipt with command, working directory, UTC interval, exit code, raw output and SHA-256. QA receipt `e399ec7c` and independent DEV-STORY-065 review `20261216-151614-@architect` cover the local `becf1e0` candidate; recheck those bindings against the final release SHA. The fresh probe covers the runnable C01 and C03–C06 checks. C02, C07 and C08 retain their separately reviewed role-neutral reader results through unchanged guide and source bytes. No check claims a live Foundry deployment.

Before publishing Compute, independently review the candidate and run the existing full validation jobs on the exact protected `feature015/release-compute-065` ref and head SHA. Record event, ref, SHA, job conclusions and rollback commit. Freeze the reachable ref after green validation. Independently review a parent pull request that changes the skills gitlink from `8680027` to that SHA; apply GitHub approval only if an actual branch rule requires it. The user merges. Read back parent main, verify the pin and run the scoped smoke checks. On any mismatch, hold DEV-STORY-065 in Deployment and correct the affected evidence. This pilot grants no acceptance to other G1–G7 work.

## DEV-STORY-064 scoped release check

The Project Owner approved the Ontology pilot with local private evidence in QUESTION-252 comment `20261216-160658-@project-manager`. Parent main commit `5f8d688a1b91dfe60a97a5799f6ebb2dbd018f8c` pins skills commit `becf1e0e5443281adc3c97da5972c5d77082a911`. This check applies to DEV-STORY-064 only. Other G1–G7 work remains open.

Bind the candidate to a clean descendant of `becf1e0`. Reviewed local candidate `0742318530a240ff08947398519f6c45d76f9d91` changes four paths: the original public `reader_packet.json` and `skill_inventory.json` under `tests/fixtures/feature015_qa/evidence/ontology066_clean_v3/public/task/`, the new `public_manifest.json` in their parent evidence directory, and the `feature015/release-ontology-064` push filter in `.github/workflows/validate.yml`. Check the two public blobs against original hashes and verify the manifest commitment. No assessor, expected result or other private receipt may occur anywhere in the public Git ancestry. Ontology guide and example bytes must match the accepted TESTEXEC-066 candidate.

Keep the original TESTEXEC-066 6/6 topic verdicts, 36/36 dimension results and J4/J5 reader outcomes bound to their reviewed source and candidate bytes. Rehash the 15 original receipts in local QA custody, including the 13 private files. Those private bytes remain under transient `.ept/tmp`; cleanup may prevent future replay. Record that limit with the public digest commitment. The prepublication QA readback at DEV-STORY-064 comment `20261216-160551-@qa-engineer` verified the public candidate, unchanged Ontology paths, three fixture scripts and 38 local links. Repeat changed-byte and target checks against the published SHA. These synthetic checks do not prove a live Foundry action.

Before publishing Ontology, independently review the exact candidate and run the existing full validation jobs on the protected `feature015/release-ontology-064` ref and head SHA. Record the CI event, ref, SHA, job conclusions and rollback commit. After green CI, independently review a parent pull request that changes the skills gitlink from `becf1e0` to that SHA with the reviewed release documents. GitHub approval applies only if the branch rule requires it; the user merges. Read back parent main, verify the pin, and run scoped navigation and fixture smoke checks. Hold DEV-STORY-064 in Deployment on any mismatch. This pilot grants no integrated G1–G7 credit.

## DEV-STORY-062 scoped release check

The Project Owner approved the bounded Pipeline pilot in QUESTION-253 comment `20261216-163159-@project-manager`, after the Ontology pin was verified. Parent main commit `d4b5f2694c1a819371eb46c1c81fd75b0d1de84b` pins skills commit `0742318530a240ff08947398519f6c45d76f9d91`. This procedure applies to DEV-STORY-062 only; the full topic, REST and integrated release checks remain open.

Bind the release to skills commit `6bb3a884d6e02b32f5aa7a1af56c5a67daf26777`, a clean descendant of `0742318`. Its five changed paths are `pal-found-dev/references/pipelines.md`, `pal-found-dev/references/pipelines/testing.md`, `maintainer/development-author-source-evidence.json`, `maintainer/offline-knowledge-audit.json`, and `.github/workflows/validate.yml`. Check the first three against the independently reviewed guide and author bytes. Recompute the audit counts, URL identities, candidate tree and retained reviewer attribution without accepting the 14 inherited REST URL omissions. Confirm the workflow change adds only the `feature015/release-pipeline-062` push trigger and retains the validation jobs. Keep the private QUESTION-202 expectation and scorer outside public Git history.

Preserve TESTEXEC-062's nine historical offline fixture/procedure PASS results and the Closed BUG-SUB-131 correction. Compare their owning guide, source and fixture hashes with the release commit, and run scoped Pipeline navigation and fixture checks on that exact tree. Record candidate SHA, command, working directory, UTC interval, output, exit code and SHA-256 for any fresh replay. An independent QA reviewer checks the current source meaning and changed-byte continuity. The separate QUESTION-202 `T05.procedure.C05` actual enrolled-tenant build, history and job-timeline observation remains PENDING. These offline checks establish no live build or tenant result.

The dedicated ref `feature015/release-pipeline-062` ran the existing full validation at exact SHA `6bb3a884`: GitHub Actions push run `49821442220`, Validate job `153504623879`, both succeeded. Recheck the remote ref and CI conclusions before the parent pull request. Independently review that request's exact skills gitlink change from `0742318` to `6bb3a884`, the separately reviewed release documents and rollback pin `0742318`; apply a GitHub approval requirement only if the branch rule requires it. The user merges. Afterward, read back parent main and its gitlink, run scoped target smoke checks, and record rollback availability. Hold DEV-STORY-062 in Deployment if the published SHA, reviewed bytes, CI, pin or smoke result differs. This pilot grants no TESTCASE-065, full 425-operation, live-tenant or integrated G1–G7 credit.
