# Role-neutral offline reader acceptance

| Field | Value |
| --- | --- |
| Scope | WORK-019; future independent FEATURE-015 topic, journey, audit and REST reader attempts |
| Owner direction | FEATURE-015 comment `20261212-160836-@project-manager` |
| Status | Project Owner authorized this strategy in FEATURE-015 comment `20261212-160836-@project-manager`. BA, Architect and Tech Lead review the matched wording and case controls; no second owner approval is required for this scope. Historical Q225, Q247, Q249 procedures and results retain their original scope. |

## Reader task

QA selects a concrete development task and freezes its candidate commit, assigned skill snapshot, task facts, permitted synthetic inputs, expected observable outcome and private scoring criteria before the reader starts. The task names the SDK or tool version, any enrollment or permission prerequisite, and whether a live tenant is available. The reader receives only the supplied task and skill materials, plus its existing knowledge. It receives no authoring history, prior answers, private rubric or scorer feedback.

Start a fresh independent role-neutral reader. Ask it to complete the task using the supplied materials and existing knowledge, avoid internet access, and stop with specific questions if a required fact or prerequisite is missing. Do not assign it a Foundry specialist persona or supply answer cues from the private rubric. A different person or agent scores the frozen response; a reviewer checks the score and source binding.

The requested output is the task result: code or configuration, the decisions needed to use it, applicable checks and expected observations, and safe recovery where the task calls for them. If blocked, the reader states what it could not determine, which step stopped, and what information or access would unblock it. QA does not turn a useful question into a completed-task pass.

## Evidence and scoring

Freeze the exact public packet, reader identity, prompt, answer and any submitted artifact. Record timestamps, candidate and source hashes, tool or SDK versions, fixture inputs and actual test outputs when used. Preserve private expected decisions outside the reader packet. If the task runs against a synthetic fixture, record that boundary; a fixture result does not establish a live Foundry effect. A changed guide, task or fixture requires a new candidate binding and review for affected cases.

QA scores the observable result against the task's expected outcome. For each applicable case, check capability and lifecycle choice; prerequisites, version, identity and access; procedure and configuration; inputs and results; success checks; and failure or recovery. A code sample must satisfy its stated input and output checks. A claimed tenant effect needs tenant evidence; otherwise score only the synthetic or described step. Record case-level results and defects with the exact failing claim or artifact.

| Outcome | QA rule |
| --- | --- |
| `COMPLETED_PASS` | Reader completed the assigned task and an independent scorer verified every applicable result and safety condition against frozen expectations. Source review confirms material Palantir-specific guidance exists locally. No internet use was observed or disclosed in this attempt. |
| `BLOCKED_ACTIONABLE` | Reader stopped and named a concrete missing fact, permission, fixture or source step with a question that an owner can answer. QA classifies whether local Palantir-specific guidance is missing. Task completion remains unproven. |
| `FAIL` | Result is wrong, unsafe, unsupported, or contradicts observed fixture/source behavior. Observed or disclosed internet use also fails the offline trial, even if the task result is otherwise correct; record task correctness separately. File the owning defect when the failure exposes a content or product gap. |
| `PENDING` | Answer, candidate binding, expected outcome, independent score or source review is incomplete. Keep the case open and name the missing evidence. |

Reader success alone does not establish local knowledge completeness: existing knowledge may supply a fact absent from the skill. QA checks material Palantir-specific claims, prerequisites and recovery against current local guidance and the approved source method. A reader blocker helps locate a gap, but QA confirms the gap against the supplied skill before filing a content defect. Optional external URLs are provenance; an essential task step must be locally available under FEATURE-015.

An available tool or activity record may corroborate how the reader worked. Record its actual channel coverage and any disclosed internet or private-source use. A private oracle or prior scorer feedback invalidates reader independence. Observed or disclosed internet use violates the trial instruction and prevents offline PASS for that attempt. QA records task correctness separately and checks whether outside use exposed a missing local Palantir-specific fact. No specific telemetry, host canary or private reasoning trace is required to score the task. Absence of telemetry does not fail the trial or prove offline reliance. If QA claims a tested host boundary, its policy and controls need their own evidence; that claim is separate from semantic task completion. Do not infer hidden reasoning or undisclosed tool use from an answer.

## Packet mapping and gate limits

Apply this method to future versions of TESTEXEC-061 beyond A01, TESTEXEC-063, TESTEXEC-072, TESTEXEC-083, BUG-SUB-107 and downstream TESTEXEC-064 after their own reviewed case and source prerequisites. TESTEXEC-065 and other integrated readers use the same owner direction when scheduled. Preserve exact prior packet hashes, answers, scores and `HOST_SCOPED_SEMANTIC` labels as historical evidence. A new task or prompt does not rescore an old answer.

TESTEXEC-061 needs individual topic, journey and 20-skill audit coverage. TESTEXEC-063 needs fourteen distinct Purpose contract decisions and retains the 261 historical formal operations. TESTEXEC-072 needs its twelve Branching and security tasks, including J9. TESTEXEC-083 needs each unresolved native operation with a selected, bounded SDK sequence; BUG-SUB-115 private expected frames remain outside reader execution. BUG-SUB-107 needs a new valid synthetic widget manifest from local guidance. TESTEXEC-064 must reconcile all 425 operations, model and error closure, and applicable journeys. Each packet freezes its own source, candidate, fixtures and expected observable outcome before dispatch.

G2, G5 and G7 remain separate. Individual successful tasks may support the matching topic or journey row after independent review; aggregate credit requires all applicable rows. G7 still requires approved claim-level source fidelity, including transient full-body same-response hashing and the scoped `Resource.restore` variance. Neither a blocked answer nor an optional activity record supplies source fidelity or release credit.

## Illustrative pilot

The first role-neutral synthetic embeddings pilot used the public SDK 1.101.0 skill snapshot and asked for a Python example embedding two short texts with a configured synchronous client and selected OpenAI model. The reported answer used `OpenAiModel.embeddings` with two inputs, `encoding_format="FLOAT"` and `request_timeout=15`, checked for two nonempty equal-width vectors, and described permission, RPC and `httpx.RequestError` handling. It cited local skill, REST contract, model, error and client-behavior paths. The pilot reported local PowerShell reads/search only and no fixture execution, credentials, internet access or live tenant call. Its answer has no durable frozen hash or independent QA score. Treat it as an unscored example of the method, with no case or gate credit.
