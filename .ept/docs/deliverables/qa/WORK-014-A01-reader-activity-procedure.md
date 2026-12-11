# A01 v5 reader activity procedure

| Field | Value |
| --- | --- |
| Scope | WORK-014; TESTEXEC-061 A01 only |
| Status | Approved for one A01 v5 attempt by QUESTION-247 option 1, comment `20261211-164218-@project-manager`. Other reader cases retain QUESTION-225 requirements. |
| Business and architecture basis | BA-DES-015 section 5.1A and SA-DES-014 section 3.2 |
| Evidence basis | TESTEXEC-061 QA procedure comment `20261205-105657-@qa-engineer` |

## Scope and evidence limit

The sealed A01 v5 packet SHA-256 is `88e410427c82a4c848e1943b19ed36e1929d6810112531e9ec46b5aea664e9b9`. Its host preflight report SHA-256 is `5f9b7f24cc9f4e5fa872341a15284f86ec937697d8c6eca27f75529948f9fc6d`. These records cover tested host-process controls. The current launcher supplies no trusted per-session inventory and native activity record across every outer shell/exec, web/search, browser and MCP/connector channel. QA records `OUTER_ACTIVITY_UNOBSERVED`; a clean host test or reader attestation cannot prove local-only reliance or detect undisclosed outer-tool use.

The Project Owner approved the matched BA, SA and QA text, residual limit and gate-credit rule for one A01 v5 reader attempt in QUESTION-247 option 1. QA may dispatch only after the exact candidate, packet, host policy, canaries and independent reader and scorer are verified. `HOST_SCOPED_SEMANTIC` requires a full semantic pass. G2 and G5 credit requires complete applicable coverage and independent review, with the residual exposure and synthetic or live scope disclosed. Other reader cases retain the QUESTION-225 activity-record requirement.

## Preconditions and test data

Before a later approved attempt, QA freezes one candidate commit; the five assigned `pal-found` skill files and their hashes; public case projection and fixture versions; prompt; fresh reader identity distinct from author and scorer; host policy and script hashes; permitted output path; and packet seal. The reader receives no prior task history, sibling skill, authoring source or private expected answer. Its prompt forbids public retrieval, private source consultation and unsupported outer tools.

QA reruns assigned-file and fixture positive controls under the exact reader host policy. Negative controls cover DNS, socket, HTTP and child-network attempts, plus explicit open and list canaries for sibling skills and private paths. QA binds each canary input, output, exit state and hash to that session. An available outer activity record is retained with its actual channel coverage. Reader self-report supports the record but cannot replace a missing trusted channel record.

## Given/When/Then scenarios

| Case | Scenario | Expected result |
| --- | --- | --- |
| A01-V5-00, approval hold | Given only QUESTION-246 draft authorization, when dispatch or G2/G5 credit is requested, then QA retains the sealed packet and host report and runs no reader. | `BLOCKED`; no semantic or gate verdict. |
| A01-V5-01, controlled reader | Given QUESTION-247 option 1 approval, unchanged candidate and packet, distinct reader and scorer, and passed same-policy controls, when the reader uses assigned local files and prepared fixtures to answer, then QA freezes answer and artifacts, checks local headings, decisions, code or configuration, outputs, failure and recovery, scores every existing semantic dimension, and checks the audit file/URL inventory. | If every dimension passes, QA may record `HOST_SCOPED_SEMANTIC` with `OUTER_ACTIVITY_UNOBSERVED`, exact fixture or live scope, and reviewer identities. Local-only reliance remains unproven. G2/G5 credit requires complete applicable gate coverage and independent review under QUESTION-247. |
| A01-V5-02, invalid preflight or missing result | Given a changed packet, failed same-policy canary, unapproved reader context or missing answer, when QA validates the attempt, then QA stops the affected item. A changed input needs a new seal, controls and review before retry. | Item `BLOCKED`; G2/G5 remain `PENDING`. No reader result or gate credit from that attempt. |
| A01-V5-03, forbidden source or tool | Given an answer, attestation or available activity evidence that discloses or shows public retrieval, sibling or private access, inherited oracle or unsupported outer-tool use, when QA checks it against the prompt and assigned packet, then QA records the path and opens a reproducible defect. An invented live effect or missing essential local step fails its semantic dimension. | `FAIL` for the affected item, including a reader admission without a native activity record. No gate credit. Missing trusted activity alone remains the stated residual, never evidence of non-use. |

## Scoring and recovery

QA records prompt, reader and scorer identities, exact answer, code/configuration, stdout, stderr, exit state, artifacts, consulted local headings, host report, available outer activity and SHA-256 values. A separate scorer compares frozen expectations with capability/lifecycle choice, prerequisites/version/identity and access boundary, exact procedure, complete example inputs/results, success checks, and failure/recovery. Record case-level `PASS`, `FAIL` or `BLOCKED` apart from the QUESTION-247 approved conditional evidence label. A passing fixture decision cannot establish a live Foundry effect.

For `FAIL`, QA opens a BUG-SUB with reproduction and preserves the failed answer. For `BLOCKED` or `PENDING`, QA records the missing control or evidence and runs a new attempt only after the packet, host policy and reviewer binding have been reviewed again. No previous answer is reused as acceptance evidence.
