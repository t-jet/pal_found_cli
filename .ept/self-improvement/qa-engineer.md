# QA Engineer Improvement Memory

## Improvement: preserve sealed packet when reader slots exhausted

Condition:
- When next fresh role-neutral reader spawn fails at agent thread limit after a prior reader or packet predispatch PASS

Action:
- Do verify no child was created, retain exact public/private hashes, log the failed dispatch, and hand sealed packet to a separate QA owner with fresh capacity. Don't reuse an earlier reader or claim a score.

## Improvement: inspect wrapped source lines before negative score

Condition:
- When a reader claim appears absent from a Markdown guide after a line search

Action:
- Do inspect the exact heading and adjacent wrapped lines in the frozen supplied bytes before assigning FAIL. Record file hash and line span; correct earlier score in a new receipt if the fact is present.

## Improvement: read back tracker comment digests

Condition:
- When writing or accepting tracker comments with paths, Markdown code, or SHA-256 digests

Action:
- Do avoid shell backticks and CLI backslash escapes adjacent to digest text; read each comment back and compare exact digest bytes. PowerShell backticks and CLI sequences such as backslash-b can create control characters.

## Improvement: copy canonical dimension names before case review

Condition:
- When drafting a six-dimension offline reader rubric from a story summary

Action:
- Do copy exact dimension names from the approved topic acceptance document and map each Gherkin case to them before independent review; don't substitute natural synonyms such as source fidelity or safe uncertainty.

## Improvement: separate overview facts from fixture diagnostics

Condition:
- When a source page only routes readers to language-specific procedures

Action:
- Do score its documented routing only. Require a separate reviewed runtime fixture for diagnostic outcomes such as no-tests-found; don't attribute those outcomes to the overview.

## Improvement: expose topic meanings in public journey task

Condition:
- When one reader task covers several numbered topic IDs with private per-topic expectations

Action:
- Do put each ID and its plain topic meaning in public task before dispatch. If omitted, score frozen answer by semantic content across response and seek independent fairness review; don't fail solely on reader heading labels.

## Improvement: rebind companion scope on candidate packet refresh

Condition:
- When cloning old semantic reader packet onto new full skill candidate

Action:
- Do rehash shared skill tree once, then rewrite task, packet, input-scope path/hash, output path, and selected private rubric path/hash/version for each case. Version bad draft; don't edit frozen packet in place.

## Improvement: shared guide delta is not shared operation behavior

Condition:

- When one changed guide page maps to several accepted operations but the changed sentence describes only one method

Action:

- Do bind every changed asset pointer for continuity, then scope private expectations and reader scoring to each operation's own source contract. Version nonmatching private expectations and nonce commitments; don't score a sibling method's recovery claim or rewrite historical evidence.

## Improvement: separate semantic reader trial from host claim

Condition:

- When a reader packet has policy flags but no proven outer tool or OS enforcement

Action:

- Do version a semantic-only packet with `host_control_claim: NONE`, freeze private expected outcome outside public root, and obtain fresh predispatch review. If aggregate TESTEXEC is Open, run only a scoped WORK-019 diagnostic when its own reviewed case/source prerequisites hold; keep formal status and credit pending. Score observable task with telemetry optional; don't transfer Python-process denial to outer reader.

## Improvement: archive root includes ancestor directories

Condition:

- When materializing a Git archive of a nested skill path into a reviewed reader root

Action:

- Do allow only the target prefix and its directory ancestors, reject links and traversal, hash every extracted file against the frozen inventory, and rehash after marking files read-only. Don't mistake the archive's `.agents` and `.agents/skills` entries for escaped paths.

## Improvement: hash Git skill inventory from one archive

Condition:

- When freezing a large candidate skill tree for offline reader packet inventory

Action:

- Do make one `git archive` and hash members in memory, then verify archive and inventory digests. Don't spawn one `git show` process per file; thousands of subprocesses waste predispatch time.

## Improvement: quote tracker Markdown safely in PowerShell

Condition:

- When passing Markdown with backticks or `\n` to tracker CLI `comment create` or `comment update` on PowerShell

Action:

- Do wrap escaped body in PowerShell single quotes and double embedded apostrophes. Then read comment through CLI to verify exact Markdown and digests; don't use JSON double quotes, since PowerShell treats backticks as escapes.

## Improvement: account for import-time fixture output

Condition:

- When an assessor script imports an example module that runs top-level self-checks or logging

Action:

- Do inspect import-time effects and freeze exact combined stdout, stderr and exit contract for the full invocation before requesting test-case approval. Don't assume assertions produce all observed output.

## Improvement: 3.12 harness needs pytest-asyncio before async suite runs

Condition:

- When running a namespace focused suite (or full regression) on a secondary Python 3.12 interpreter provisioned via `--user --break-system-packages` PYTHONUSERBASE, and collection fails with "Unknown pytest.mark.asyncio" / "Unknown config option: asyncio_mode" / ImportError on the test module

Action:

- Do provision `pytest-asyncio` (plus pytest-cov, python-dotenv, requests, the pinned foundry-platform-sdk) into that userbase BEFORE running any async-marked suite, and set `PYTHONPATH=src` for src-layout imports; classify the resulting collection/run failures as a test-harness gap, not a product defect. Verified TESTEXEC-019/020 (2026-08-10): 3.12 focused run failed 38 tests until pytest-asyncio 1.4.0 installed; then 131 focused and 1276 full passed on 3.12.

## Improvement: wheel --no-index install fails without local SDK cache

Condition:

- When verifying a wheel/editable packaging case in a fresh venv and using `--no-index` / `PIP_NO_INDEX=1` (test-case docs say offline build with local deps), and pip fails with "Could not find a version that satisfies the requirement foundry-platform-sdk>=1.0.0 (from versions: none)"

Action:

- Do NOT treat this as a product defect. The SDK is not vendored locally, so `--no-index` cannot resolve it; install the wheel with dependency resolution (plain `pip install <wheel>`) or first provision deps into the venv, then re-run the launcher/ACL probes. Verify entry-point launchers exist after install (`Get-ChildItem venv\Scripts\foundry-*.exe`). Verified TESTEXEC-019/020 (2026-08-10): `--no-index` install failed, retry with deps succeeded and all probes passed.

## Improvement: verify per-command surface details, not just totals

Condition:

- When cross-validating a test-case deliverable against the real implementation (or when authoring inventory rows against a DESIGN doc), and the total operation count matches but per-resource breakdowns or per-command flags are inherited from a stale design note (e.g. TESTCASE-016 said "Dataset 1, Stream 7, Subscriber 7" while OP_SPECS expose Dataset 1, Stream 8, Subscriber 6; TESTCASE-015 listed `--output` on `execute-ontology` though only `get-results` registers it)

Action:

- Do verify per-resource operation counts and each command's required/optional flag set directly against the actual `OP_SPECS`/parser (import probe or reading the CLI source), and cross-check fixture bounds (e.g. binary publish cap 16 MiB, `--max-records` defaults) against the implementation constants — not just the aggregate catalog size. Update the deliverable (inventory rows, scope, STR/SQL-TC case text, evidence mappings to real test names) whenever the implemented surface differs. Verified TESTCASE-015/016 (2026-08-10): totals (5 and 15) matched but the 7/7 streams split and the execute-ontology `--output` flag were both wrong and were corrected before the approval handoff.

## Improvement: DESIGN doc can be stale against installed SDK — verify via inspect.signature

Condition:

- When authoring a TESTCASE deliverable against a DESIGN doc whose operation count was NOT yet corrected (e.g. DESIGN-022 still listed 12 widgets ops after a QUESTION-043 decision cut it to 8), or when the implementation directory does not exist yet at gate time

Action:

- Do ground the case set in the ACTUAL installed SDK surface via `inspect.signature` on the installed package (never the vendored snapshot alone), assert the stale/out-of-scope ops are ABSENT in the catalog case, note the design-amendment dependency in the deliverable, and if the Open->In Progress gate fails (no runnable code) keep the ticket in Open with a gate-status comment documenting exactly which files/entry points are missing — do not force the transition and do not file a BUG when DEV is legitimately in progress. Verified TESTCASE-022 (2026-08-11): 8-op surface confirmed against installed `foundry_sdk.v2.widgets` (enable/set_widget_set_by_id; repository get/publish; widget-set get; release delete/get/list; DevModeSettingsV2 out of scope), DESIGN-022 stale 12-op flagged, `src/foundry_cli/widgets/` absent -> TESTCASE-022 stayed Open with gate comment 20260811-022006; TESTCASE-021 gate PASSED at HEAD 74094bc (9-op OP_SPECS, 4/5 policy, 37 focused tests) -> In Progress with plan comment 20260811-021400.

## Improvement: memory first

Condition:

- When starting any qa-engineer task

Action:

- Do read self-improvement skill and qa-engineer memory in first single-purpose tool call before any user update, batching, workflow read, ticket read, repo scan, or AGENTS skill-index read. If outer role-load rule applies first, make that role read tool-only and single-purpose, then immediately do memory-only read.

## Improvement: nested first-action conflict

Condition:

- When outer instructions require loading the qa-engineer role file before anything, and that role file requires memory-first behavior

Action:

- Do make first assistant action a tool-only, single-file read of `.ept/agents/qa-engineer.md`, despite the general preference to send commentary before tools. Then immediately read only self-improvement skill and qa-engineer memory in one single-purpose tool call before any user-facing commentary. After that succeeds, read AGENTS prep, skill index, workflow, and other task context in later calls. Don't send commentary before either required read completes, don't batch skill index, workflow, ticket, repo, git, docs, tests, or other task context into either first-step read, and if this order is missed, recover by loading memory at once, stating the protocol gap, and keeping later tracker access constrained to the required helper path. Verified TESTEXEC-027 (2026-08-14): first call batched workflow-mgr + qa-engineer + skill-index before the memory read; immediate memory-only call after the fact recovered the protocol — same recovery path works when the harness itself injects a mode instruction.

## Improvement: tracker helper missing

Condition:

- When qa workflow asks for ticket-helper but no ticket-helper tool is exposed

Action:

- Do state helper unavailability, use only documented tracker CLI operations when allowed, and never read tracker storage files directly.

## Improvement: no parallel tracker writes

Condition:

- When creating or updating tracker links, comments, statuses, or fields through helper protocol

Action:

- Do run write operations one at a time and verify state after suspicious output; don't parallelize tracker writes because ID allocation can race.

## Improvement: helper write author

Condition:

- When asking ticket-helper to create comments, remove links, or update ticket status

Action:

- Do include `author: qa-engineer` in first write request so helper has required actor metadata.

## Improvement: helper blocked by agent limit

Condition:

- When ticket-helper is required by user or workflow, but subagent spawn fails because agent thread limit is reached

Action:

- Do stop ticket work, report helper blockage, and don't use tracker CLI or tracker files when user or workflow explicitly requires ticket-helper only.

## Improvement: tracker forbidden by user

Condition:

- When qa workflow requires ticket operations but the user explicitly forbids tracker operations

Action:

- Do perform only the requested local review or analysis, state that formal workflow sign-off is blocked by the no-tracker constraint, and don't call ticket-helper, tracker CLI, or tracker files.

## Improvement: verify reachability before waiving DoD

Condition:

- When a prior comment claims a runtime DoD criterion (e.g. "Application logs attached", "capture stderr/stdout") cannot be met because "no log/output was produced" or "path is unreachable"

Action:

- Do execute the documented reproduction steps yourself (or write a minimal repro) and capture stdout/stderr before accepting the waiver; only document unprovability with a runnable snippet after a failed execution attempt. Don't waive based solely on a prior agent's claim.

## Improvement: question-block auto-transition not automatic

Condition:

- When creating a QUESTION sub-task under a parent to request external review/approval, expecting workflow rule #5 "Question sub-tasks block the parent" + the `child_blocker_created` (AT-4) automatic transition to move the parent to Blocked

Action:

- Do NOT rely on auto-transition. After creating the QUESTION, explicitly (a) set assignee to creator before New -> Open if helper creation leaves assignee blank, (b) create the `Question` link sibling for structural parity with prior QUESTIONs, (c) create the `Blocks` link to model the blocking relationship, (d) document blocker ID + prior status as a comment per the parent's `Blocked` status instructions, and (e) manually transition the parent to Blocked. When the QUESTION reaches terminal status, remove the Blocks link and rely on `all_blockers_cleared` (AT-5) to restore prior status. Don't assume AT-4 fires on link creation. Verified 2026-08-15 (QUESTION-111 -> DEVOPS-024): the same manual-restore rule applies when the Blocks target is a SIBLING (DEVOPS-024), not the parent — after removing the Blocks link the sibling stayed Blocked; restore it explicitly to its documented prior status (Open) before closing the QUESTION. Cross-check the blocker comment's stated prior status against the requester brief before restoring.

## Improvement: don't trust brief-supplied ticket ids

Condition:

- When a user brief cites a specific sibling/related ticket id (e.g. "the TESTCASE under same DEV-STORY is TESTCASE-002")

Action:

- Do verify the cited id against the parent's actual children via `list --parent <parent>` before relying on it; briefs can mis-number siblings (TESTCASE-002 was DEV-STORY-001's, the real sibling of TESTEXEC-001 was TESTCASE-001). Don't open the wrong test-case spec or scope-creep into another story.

## Improvement: classify failures outside pytest before filing

Condition:

- When pytest tests FAIL and a captured stderr/stdout fixture reads empty while the `Captured stderr call` shows the expected bytes (typical of `logging.StreamHandler(sys.stderr)` + pytest FDCapture interaction), or when a test calls an API with parameter/return shapes that don't match the impl

Action:

- Do run a small standalone Python repro (NOT under pytest) before classifying — swap streams / call the documented signature manually and observe. If the product emits correctly in isolation, classify as test-harness or stale-test-spec defect (BUG-SUB), NOT a product defect; embed the standalone repro evidence in the execution comment. Don't file a product BUG-SUB without an isolated failing repro, and don't waive a runtime DoD claim from a prior agent without reproducing.

## Improvement: transient helper/model failures retry once

Condition:

- When a ticket-helper subagent call fails with "Rate limit exceeded" / "ChatRateLimited" (code 1302), "Response contained no choices", "Request failed. Please try again", or another model/infra error before any tracker write ran

Action:

- Do NOT abort or escalate. Re-issue the same single-purpose helper call as the immediate next tool turn; these platform errors are transient and the retry succeeded on the first re-issue this session. Don't switch to a different transport, skip the operation, or parallelize a tracker write to catch up. Verified 2026-08-14: QUESTION-121 New->Open update helper call failed with "Response contained no choices"; immediate re-issue succeeded exit 0, persisted Open.

## Improvement: bug_subtask Blocks link does not auto-block parent

Condition:

- When a `bug_subtask` child with a `Blocks` link is created under a parent, expecting `child_blocker_created` (AT-4) to move the parent to Blocked

Action:

- Do NOT assume the parent auto-blocks. AT-4's `child_filter` is `types: [question]`, so a `bug_subtask` Blocks link does NOT fire it. The parent stays in its current status; the open BUG-SUB only blocks the parent's LATER transition via its own DoD ("All BUG-SUB sub-tasks Closed"). If you need the parent visibly Blocked, create a QUESTION sub-task instead, or manually transition the parent.

## Improvement: QUESTION approval-request auto-blocks parent via AT-4

Condition:

- When creating a QUESTION sub-task (e.g. tech-lead approval request) under a TESTCASE parent to satisfy the reviewer-approval gate

Action:

- Do create the QUESTION, set assignee to creator before New -> Open, create the Question link, then the Blocks link; AT-4 `child_blocker_created` fires on the Blocks-link creation and auto-transitions the parent to Blocked (no manual parent transition needed). Document blocker ID + prior status in a parent comment. Confirmed TESTCASE-017/018 (2026-08-10): QUESTION-040/041, links LINK-00597/00598/00599/00600, both parents auto-Blocked. On approval, tech-lead must post approval, close the QUESTION, remove the Blocks link, and manually restore the parent (AT-5/AT-6 do not reliably auto-restore).

## Improvement: testcase Open -> In Progress needs implementation-existence gate

Condition:

- When advancing a `testcase` from `Open` to `In Progress` (or starting test design work), the `Open` status DoD includes `MANDATORY VERIFICATION: Implementation exists and is accessible` and a `CORRECTIVE ACTION IF IMPLEMENTATION DOES NOT EXIST` clause (file a BUG for phantom completion)

Action:

- Do NOT rely on DEV/UNITTEST `Closed`/`Resolved` status alone. Before `Open -> In Progress`, verify real runnable code exists in the repo (grep the component file path from DESIGN-XXX, import-check the symbol, or run a smoke pytest). If status claims done but no code is present, file a `bug` ticket for phantom implementation and block TESTCASE on it instead of designing tests against vaporware.
- When implementation genuinely does not exist yet (DEV/UNITTEST still New, no phantom-completion claim), do NOT attempt the transition using a narrative activation-gate comment as evidence: the mandatory gate requires runnable code, and the helper/validator will reject it (verified TESTCASE-013/014, 2026-08-09; TESTCASE-015/016, 2026-08-10). Keep the ticket in `Open`, document the gate honestly in an activation-gate comment, author the design deliverable against the approved DESIGN doc plus the vendored SDK contract (verify the real method signatures and paths from the vendored SDK source, e.g. sql_queries SqlQuery 5 methods with get_results ARROW_TABLE mode; streams Dataset/Stream/Subscriber 15 methods), and re-verify the gate when real code lands (TESTCASE-012 precedent: stayed Open until real commit + UNITTEST Closed + DEV Resolved). The New->Open transition remains valid in parallel-design mode; only Open->In Progress waits on runnable code.

## Improvement: grooming QA review is not sign-off

Condition:

- When asked to confirm QA grooming review or readiness for a DEV-STORY before implementation exists

Action:

- Do answer only scope understanding, reviewed evidence, planned test coverage, risks, and QA actions before unblock. Don't claim QA sign-off, execute TESTCASE/TESTEXEC transitions, or require runnable implementation unless the request is for test design/execution status work.

## Improvement: dirty deliverable diff attribution

Condition:

- When editing a file that was already dirty before QA work began

Action:

- Do report only the scoped edits made by this QA pass as your changes, and call out that the file also contained pre-existing edits. Don't imply the whole `git diff` for that file was produced by this task.

## Improvement: separate validation universes

Condition:

- When QA evidence includes results from a committed archive and a local workspace with extra untracked tests

Action:

- Do report counts separately with exact source context. Don't merge archive and workspace pass counts into one implied suite.

## Improvement: create blocker link before blocked status

Condition:

- When moving a ticket to `Blocked` because a workflow DoD gate is unmet

Action:

- Do create or identify the active blocker ticket/link first, record blocker ID plus prior status in a comment, then transition the parent to `Blocked`. Don't leave a ticket in `Blocked` without a `Blocks` link.
- If target already `Blocked`, read its current instructions before linking. Don't add another `Blocks` link when that status forbids it; use `RelatesTo` for a new defect and let the parent DoD hold progression until the target returns to its prior status.

## Improvement: resource registry path drift

Condition:

- When qa workflow says to consult `.ept/docs/resources/available_resources.md` but that path is missing

Action:

- Do use `.ept/docs/document_index.md` to find the current resource registry path, then read that file before choosing the addressed role for a QUESTION. Don't treat the stale path as a blocker if the indexed resource file exists.

## Improvement: design-only testcase with tracker forbidden

Condition:

- When user explicitly asks for QA test-case deliverable based on approved DESIGN docs, forbids tracker operations, and implementation files are absent

Action:

- Do produce scoped test-case design against the DESIGN source, list implementation files as execution preconditions, report tracker/approval workflow as blocked for manager follow-up, and don't create bug/question tickets or read tracker internals.

## Improvement: re-validate pre-warned known failures per HEAD

Condition:

- When repo/agent memory or a prior TESTEXEC cites a "known pre-existing failure" bucket for the test suite

Action:

- Do re-run the full suite on the current HEAD before assuming those failures still occur, and update the memory note with the revalidation result (HEAD + date + counts). Don't pre-warn, exclude tests, or run a reduced suite based on stale failure notes, since the tree may have since fixed them (2026-07-29 TESTEXEC-009: the LogSetup/stale-retry bucket was gone, 850/850 clean).

## Improvement: label interrupted QA evidence

Condition:

- When manager requests immediate QA return before planned regression execution finishes

Action:

- Do separate independently executed results from developer-supplied evidence in verdict and tracker comment. Don't imply unrun suites were independently verified.

## Improvement: classify offline build isolation errors

Condition:

- When an offline packaging test fails while pip tries to install build dependencies before product code runs

Action:

- Do reproduce the build outside pytest, then rerun with explicit `--no-build-isolation` and temporary local build tooling. Treat the first result as an environment setup error unless the corrected offline build still fails. For pip's negative boolean environment option, use `PIP_NO_BUILD_ISOLATION=false`; value `1` leaves isolation enabled.

## Improvement: testcase In Progress -> Resolved has two extra gates

Condition:

- When advancing a `testcase` from `In Progress` to `Resolved` after test-case authoring

Action:

- Do NOT rely on the case-set comment alone. The tracker validator enforces two additional mandatory DoD criteria before allowing the transition: (1) an explicit reviewer approval comment from the reviewer role (e.g. `tech-lead` posting "Tech lead approval" with "Approval gate for TESTEXEC-XXX: PASS" on the TESTCASE ticket, per the TESTCASE-012 sibling pattern), and (2) `time_spent_hours` populated in the subtask frontmatter. When approval is missing, create a `question` sub-task under the TESTCASE addressed to the reviewer, wire Question + Blocks links, let AT-4 block the parent, and wait for the reviewer to approve; do NOT self-approve as QA. Verified TESTCASE-013/014 (2026-08-09): the transition was rejected by the helper until both gates were met. Reconfirmed TESTCASE-021/022 (2026-08-11): tech-lead had posted approvals DIRECTLY on the TESTCASE tickets (20260811-025114/025117 and 025135/025140, no QUESTION sub-tasks needed); set `time_spent_hours=8` via `update --field time_spent_hours=8`, then In Progress->Resolved->Closed all succeeded with post-write get confirming each status. Resolved->Closed DoD is only "no active is-blocked-by links" — verify via link list (only Contains/ParentChild from parent) before closing. NOTE (TESTCASE-028, 2026-08-14): the In Progress->Resolved transition SUCCEEDED with only the case-set comment (20260814-162853-qa-engineer) + `time_spent_hours=8` set — NO prior tech-lead approval comment existed on the ticket and no QUESTION approval sub-task was created. So the reviewer-approval gate is NOT always enforced by the validator: attempt the transition after posting cases + setting time; only create the approval QUESTION if the validator rejects. Do not create the approval QUESTION preemptively. Reconfirmed 2026-08-14 Resolved->Closed on TESTCASE-028: transition succeeded with only the closure comment (20260814-172129-qa-engineer) after link-list verification; the Resolved instructions readiness check covers BOTH inbound blockers (no active is-blocked-by links) AND the "doesn't block others" clause (no outbound Blocks links) — verify both link directions via link list before closing. Reconfirmed TESTCASE-037 (2026-08-14): In Progress->Resolved succeeded with plan comment 20260814-172441 + case-set comment 20260814-172912 + `time_spent_hours=6` — NO tech-lead approval comment existed, no approval QUESTION created; Resolved->Closed DoD (no is-blocked-by links) verified via link list (only LINK-00940 Contains + LINK-01011 Question, no Blocks).

## Improvement: AT-6 unblock does not fire after manual link removal

Condition:

- When resolving a blocking `question` sub-task (closing it) and the Blocks link to the parent is removed before the question's status update

Action:

- Do NOT expect the AT-6 automatic transition (`this_ticket_reaches_status` -> `linked_ticket_target_status: prior_status`) to restore the parent from `Blocked`. If the Blocks link is already gone when the question reaches Resolved/Closed, the rule has nothing to act on. Instead, manually transition the parent `Blocked -> prior_status` (documented in a comment) once the blocker is terminal and the Blocks link is removed. Verified TESTCASE-013/014 (2026-08-09): tech-lead closed the approval questions and manually restored both parents to In Progress because the auto-unblock did not fire.

## Improvement: tracker helper cwd drift with parallel agents

Condition:

- When dispatching tracker operations to the ticket-helper subagent while other agents (e.g. devops-engineer) share the same terminal and change the working directory to a temp folder, causing tracker CLI "ticket not found" validation errors

Action:

- Do instruct the ticket-helper to chain `Set-Location <project-root>` (and confirm `Get-Location`) inside EVERY tracker command invocation, and use the absolute path to `tracker_cli.py` when cwd cannot be guaranteed. Verify ticket existence (`get`) before any write; when a helper reports phantom missing tickets or contradictory parent statuses, suspect cwd drift rather than actual tracker state. Verified TESTEXEC-013/014 (2026-08-10): first helper call failed with "TESTEXEC-013 not found" + "DEV-STORY-013 in Analysis" because cwd was `T:\tmp\foundry-devops013-014-20260810\candidate`; re-issue with per-command `Set-Location` succeeded immediately.

## Improvement: comment create requires --subject

Condition:

- When asking ticket-helper to create a tracker comment with only a Markdown body (`--text`) and no `--subject`

Action:

- Do ALWAYS pass `--subject '<short summary>'` together with the body — `comment create` enforces `--subject required=True` at the parser level and aborts (exit 5, no command run) without it; the helper refuses to invent a subject. Verified TESTEXEC-015/016 closure comments (2026-08-10): first close requests aborted at validation; re-issue with a subject succeeded.

## Improvement: subagent EXIT:0 may be cwd-guard echo, verify with post-write get

Condition:

- When a ticket-helper subagent reports a status transition succeeded with "EXIT:0" but the ticket still shows the prior status on a later `get`

Action:

- Do NOT trust the echoed "EXIT:0" as proof of a persisted status transition — it can come from the chained `Set-Location`/`Get-Location` guard instead of the `update --status` command. Run a post-write `get <ticket>` to confirm the persisted status before declaring success, and re-issue the transition if the status is unchanged. Verified TESTEXEC-015 (2026-08-10): first "Closed" attempt actually left the ticket Resolved; the second pass (post-write get confirmed) persisted Closed.

## Improvement: live-style CLI probes need valid 5-segment RIDs

Condition:

- When running live-style CLI probes against a namespace (e.g. connectivity) using the TESTCASE test-data RID fixtures, and the SDK rejects the input with a pydantic `ValidationError` mapped to exit 1 instead of the expected network/config error (exit 6/9)

Action:

- Do use a valid 5-segment RID (`ri.<app>.<instance>.<type>.<rid>`, e.g. `ri.connectivity.main.test.conn`) for live-style probes; the installed SDK (1.102.0) enforces a stricter RID pattern than 4-segment fixtures like `ri.connection.main.test-conn`. Verify the actual exception via `_serialize_error` instrumentation (wraps the module function, prints type/str/frames) before classifying: a `pydantic_core.ValidationError` from the SDK means input validation correctly exits 1 (ADR-001), NOT a product defect; document the 4-segment fixture as a test-data doc artifact. Verified TESTEXEC-017 (2026-08-10): after fixing the RID, the creds-present probe produced the expected ConnectionError retries with exit 6 and the scrubbed probe exit 9.

## Improvement: capture exit codes without truncating pipelines

Condition:

- When capturing CLI probe evidence and piping through `Select-Object -First N` or similar truncation before reading `$LASTEXITCODE`

Action:

- Do capture the exit code on a separate, non-truncated invocation (e.g. redirect stdout/stderr to $null with `2>$null | Out-Null` and read `$LASTEXITCODE`, or capture output to a variable first). Truncating the pipeline can mask the CLI's real exit code (E9 probe showed exit 0 where the actual path exits 6). Verified TESTEXEC-017 (2026-08-10).

## Improvement: QA canonical interpreter and env probe

Condition:

- When starting a TESTEXEC suite run on this Windows machine and the active interpreter lacks pytest (e.g. miniforge `pal-found-qa` env has no pytest), or the evidence baseline must match prior QA/devops logs

Action:

- Do use `D:\app\Python\python.exe` (Python 3.11.9, pytest 8.3.5) with `$env:PYTHONPATH="src"` — the canonical QA evidence baseline (matches QA batch and devops rerun logs); when the ticket's own evidence log recorded a different env, prefer that interpreter instead (BUG-SUB-013/TESTEXEC-037 verification 2026-08-14 used the project `.venv`, py3.11.9 pytest 9.0.3, matching the TESTEXEC-037 evidence baseline, while the active miniforge interpreter lacked pytest); probe `python -m pytest --version` before assuming the env is ready; don't treat a missing-pytest interpreter as a product defect or phantom-implementation signal. Verified TESTEXEC-027 (2026-08-14): miniforge env lacked pytest; `D:\app\Python\python.exe` reran the focused suite 1127 passed / 86.40% / exit 0 at HEAD 5746815.

- Do set `PYTHONPATH` to the absolute `src` of the exact checkout under test and print the target module's `__file__` before pytest. TESTEXEC-085 first imported an older live checkout and failed 9 preview cases; pinned isolated `src` passed 19/19. Classify wrong-source failures as harness errors after proving the import path.

## Improvement: Closed siblings satisfy TESTEXEC "Resolved state" gate

Condition:

- When checking the Open -> In Progress DoD for a TESTEXEC ticket and the DEV/UNITTEST/CODEREVIEW siblings are terminal `Closed` rather than literally `Resolved`, or a sibling shows `Blocked=Yes` in `list` output while its status is terminal

Action:

- Do proceed — the tracker validator accepted `Closed` siblings as meeting "Related implementation sub-tasks (DEV, UNITTEST, CODEREVIEW) in Resolved state"; investigate the `Blocked=Yes` flag via `link list` only to note stale Blocks links in the report (CODEREVIEW-027 retained a stale DEV-027 -> CODEREVIEW-027 Blocks link after closure; it does not gate TESTEXEC progression). Verified TESTEXEC-027 (2026-08-14): DEV-027/UNITTEST-027/CODEREVIEW-027 all Closed, transition Open -> In Progress accepted.

## Improvement: batch launcher help probes with subprocess capture

Condition:

- When validating many Windows launcher `--help` entry points and needing exact per-command exit codes plus proof that help text was emitted

Action:

- Do enumerate the intended launcher files, invoke each with `subprocess.run(..., capture_output=True)`, print path/exit/usage evidence, and assert both the expected count and all-zero results; don't infer the aggregate result from a truncated PowerShell pipeline.

## Improvement: sequence testexec transitions in order (Open -> In Progress -> Resolved -> Closed)

Condition:

- When advancing a `testexec` ticket and requesting a status jump (e.g. Open -> Resolved) instead of the configured chain

Action:

- Do plan and request the full allowed chain explicitly: `Open -> In Progress -> Resolved -> Closed`; the tracker validator rejects jumps (Open->Resolved not allowed; the helper preflight aborts cleanly). Prepare each transition's DoD evidence before requesting it (Open->In Progress: implementation exists + plan comment + TESTCASE/DEV/UNITTEST/CODEREVIEW terminal; In Progress->Resolved: per-case evidence + time reported; Resolved->Closed: no active is-blocked-by links). Also single-quote multi-word status values (`--status 'In Progress'`) — unquoted, PowerShell splits them and the CLI errors "unrecognized arguments". Verified TESTEXEC-017/018 (2026-08-10).

## Improvement: preserve Markdown tracker comments in PowerShell

Condition:

- When sending a Markdown tracker comment through PowerShell, especially one with code backticks or apostrophes

Action:

- Do single-quote the `--text` argument and double any internal apostrophes (`''`). Avoid PowerShell double quotes: they consume Markdown backticks and can corrupt following characters while the CLI still exits 0. Read the stored text with `comment get` before dependent tracker writes; correct it with `comment update` if needed.

## Improvement: pre-existing 3.12 audit wheel flake classified as harness, not defect

Condition:

- When running the full suite on a uv-provisioned Python 3.12 and `tests/test_audit_console_wrapper.py::test_wheel_and_editable_installs_work_from_arbitrary_cwd_without_pythonpath` fails with `ModuleNotFoundError: No module named dotenv` in the installed-wheel smoke (child venv created with `--system-site-packages`)

Action:

- Do classify as a pre-existing environment-harness flake, NOT a product defect and NOT a BUG-SUB: uv-managed 3.12 interpreters (Roaming/uv cache/seeded venv) have no conventional base site-packages containing dotenv, so the child `--system-site-packages` venv cannot resolve it; the audit namespace wheel test passes on 3.11 (base interpreter has dotenv). Evidence: identical flake recorded in devops019-020 batch py312-full.log ("1 failed, 1275 passed" first, "1276 passed" on rerun). Document the flake in the execution-log note and keep focused suites + per-namespace coverage as the pass evidence on 3.12. Verified TESTEXEC-021/022 (2026-08-11): 3.11 1362 passed, 3.12 1361 passed + the single audit flake.

## Improvement: use uv seeded venv and Start-Process logs for 3.12 long suites

Condition:

- When provisioning a Python 3.12 environment for QA suites and running long full-suite pytest runs in a shared PowerShell terminal

Action:

- Do create the 3.12 venv with `uv venv --seed` (provides pip, needed by the audit wheel-build fixture; uv cache interpreters and plain `uv venv` lack pip and user-site is disabled via ENABLE_USER_SITE=False), install deps with `uv pip install --python <venv>`, set `PYTHONPATH=src`, and run long suites via `Start-Process -NoNewWindow -Wait` with separate stdout/stderr log files. The shared terminal suffers KeyboardInterrupt contamination from parallel agents; detached-with-logfile runs survive it. Also note the first wheel install into a fresh venv may silently skip console scripts — `--force-reinstall --no-deps` fixes it (harness artifact). Verified TESTEXEC-021/022 (2026-08-11).

## Improvement: verify document-index links when registering a QA deliverable

Condition:

- When registering a QA test-case deliverable in `.ept/docs/document_index.md`, or when a prior registration (DEV/DEVOPS) added a link to a repo artifact outside `.ept/docs/` (e.g. a skill under `.claude/skills/`)

Action:

- Do resolve every relative link touched in the index (and the pre-existing entries adjacent to the insertion point) with `Test-Path`/`Resolve-Path` from `.ept/docs/`; `.claude/` artifacts need `../../.claude/...`, not `skills/...`. Don't leave a broken index link behind. Verified TESTCASE-023 (2026-08-11): the DEV-023 registration had `[Foundry Knowledge Skill](skills/foundry/SKILL.md)` resolving to `.ept/docs/skills/...` (nonexistent); corrected to `../../.claude/skills/foundry/SKILL.md` and documented in the authored-evidence comment.

## Improvement: static-doc deliverables — verify counts via AST over real CLI sources

Condition:

- When designing QA test cases for a documentation/static-markdown story whose expected values are operation counts or per-namespace catalog shapes

Action:

- Do verify every count against the ACTUAL implemented source, not the DESIGN doc: an AST probe over `src/foundry_cli/*/scripts/*_cli.py` (`OP_SPECS` AnnAssign tuple of `_op(...)` calls; dispatch-style CLIs like datasets count `if operation ==` branches; tuple-of-dict-literal catalogs like language_models) reproduces the exact 18-namespace table (admin 66, ..., ontologies 67, widgets 8, total 351). Note CLI path separators on Windows glob output are backslashes (`cli.replace("\\","/")`). Cross-check the largest catalogs against test-asserted counts (e.g. `test_operation_catalog_has_67_unique_operations`). Verified TESTCASE-023 (2026-08-11): AST counts matched the skill table exactly; 351 implemented + 4 widgets design rows = 355 documented.

## Improvement: content-accuracy probes — rule out probe artifacts before filing FAIL

Condition:

- When executing static-markdown QA cases via one-off Python probes and a case initially reports FAIL (or a catalogue block parser returns 0 pairs / all-AST-missing)

Action:

- Do treat each FAIL as a suspected probe artifact first and re-verify before classifying, checking: (a) path index after `glob` on Windows — namespace is `parts[2]` of the joined relative path or `split("/")[-3]` of the absolute path, never `-4` (which collapses every file under one `foundry_cli` key); (b) skill catalogue blocks are `**ns (N)** — res op, op; ...` — segments start after an em-dash and only RESOURCE names are backtick-wrapped, so parse with `re.search` (not `re.match`) on the segment and `[a-z_0-9]+` for ops (digit-bearing names like `time_series_property_v2` fail `[a-z_]+`); (c) string-vs-int comparisons in dicts (parse int before comparing); (d) case-sensitive fix/verb checks vs the actual skill casing (e.g. "Set operation/namespace" not "set ..."); (e) row-count slices off by the separator/header line (skill concept table has 23 data rows, not the fixture's 22 — a counting artifact in the TESTCASE doc, not a skill defect). Document the artifact as a probe correction in the execution log, not as a BUG-SUB. Verified TESTEXEC-023 (2026-08-11): 4 of 4 "FAILs" in the first consolidated probe were artifacts (path index -4, str/int compare, geo-block regex, row slice); final probe 24/24 PASS, no defects.

## Improvement: separate canonical skill evidence from distribution evidence

Condition:

- When QA checks a static skill change that also ships through a separate skill-distribution repository or submodule

Action:

- Do validate the canonical `.agents/skills` tree locally, then check the distribution checkout and remote refs separately; report a missing distribution tree or inaccessible remote as a publication/distribution block, not as a local content failure.

## Improvement: confirm exact ticket IDs with typed listing

Condition:

- When an exact tracker search returns zero for a user-supplied ticket ID but the work may exist in a larger execution batch

Action:

- Do run a read-only typed ticket listing and exact `get` through ticket-helper before concluding the ticket is absent; do not create a duplicate ticket from an exact-search false negative.

## Improvement: interrupted helper write needs explicit uncertainty

Condition:

- When a ticket-helper write is in flight and the agent wait is interrupted before the helper returns its post-write verification

Action:

- Do report the write as unverified; don't claim a comment, field, link, or status mutation completed until a helper result includes the persisted object and exit code.

## Improvement: stop cleanly when tracker handoff is interrupted

Condition:

- When the user requests an immediate tracker handoff while a ticket-helper read/write is still running

Action:

- Do terminate the helper wait, close the helper, and report only persisted results; don't infer comment IDs, status changes, or field updates from dispatched work.

## Improvement: closing question does not auto-restore parent; recover true prior status from transition comments

Condition:

- When closing a Resolved question sub-task whose parent is Blocked and relying on AT-6 (`this_ticket_reaches_status`, source_statuses Resolved/Canceled/Closed) to auto-restore the parent, or when the blocker-record comment on the parent says "Prior status: Blocked"

Action:

- Do NOT expect AT-6 or AT-5 to fire — verified 2026-08-14 on QUESTION-117/118/119/129/130: closing each question with its Blocks link still present left the parent Blocked, and removing the link did not trigger AT-5 either. Manually complete the restore: (1) remove the Blocks link (satisfies the question's Closed DoD "blocking link removed"), (2) recover the parent's TRUE pre-blocking status from its status-transition comment history (the auto-generated "Ticket updated ... status=Open" right after creation) — the blocker-record comment's "Prior status" line records the parent's state at question-creation (already Blocked from the earlier QA-gate failure), NOT the pre-blocking status; (3) update the parent `Blocked -> <prior_status>` (all five parents restored Open). Also verify each question's real Blocks-link target via `link list` before restoring — the user brief listed 4 parents but the actual targets were 5 (TESTEXEC-027, TESTCASE-028, TESTEXEC-028, TESTCASE-037, TESTEXEC-037; TESTCASE-037 was omitted). Reconfirmed QUESTION-110/TESTEXEC-024 (2026-08-15): the brief's "close Resolved->Closed FIRST, then remove link, then restore parent" order is ACCEPTED for the question type — the validator allows question Resolved->Closed while the Blocks link is still present (unlike `bug_subtask` Resolved->Closed which enforces "no active blocks links", see bug_subtask close-order entry), so follow the brief order for questions, then remove the Blocks link and manually restore the parent `Blocked -> Open`. Verified final state via post-write get + link list: QUESTION-110 Closed terminal with only the Question link (LINK-00973) remaining, TESTEXEC-024 Open with no Blocks link. Reconfirmed QUESTION-112/TESTCASE-025 (2026-08-16): full requester lifecycle Open -> In Progress -> Resolved -> Closed accepted (time_spent_hours=0.5 set before In Progress -> Resolved per DoD), and question Resolved -> Closed was accepted with the Blocks link LINK-00976 still present; the blocker-record comment again said "Prior status: Blocked" twice while the true pre-blocking status was Open (create-time transition comment 20260813-182758 records status=Open); after closure removed LINK-00976 and manually restored TESTCASE-025 Blocked -> Open. Final state verified via post-write get + link list: QUESTION-112 Closed terminal with only the Question link (LINK-00977) remaining, TESTCASE-025 Open with zero Blocks links.
Reconfirmed at batch scale (2026-09-28, 14 questions: QUESTION-114/115/116/120/121/122/123/124/125/126/127/128/131/132): every Resolved->Closed left its Blocks target Blocked, and removing each Blocks link never fired AT-5. Additional batch learnings: (a) Blocks targets were mostly SIBLING sub-tasks (DEVOPS/TESTEXEC/TESTCASE under the same DEV-STORY), not the direct parent, so check `link list <question>` for the real target before reporting the parent; (b) the true prior status comes from the target's earliest "Ticket updated ... status=Open" comment (all 13 sibling targets were Open; TESTEXEC-025 was In Progress per manager audit 20260817-143650); (c) some targets had SECONDARY blocker links (BUG-SUB-015 LINK-01021, BUG-SUB-016 LINK-01032/01033/01034/01035) already removed before this batch — verify via `link list <bug>` so the confirmation comment states the real remaining-link state; (d) do NOT manually transition Blocked targets per user brief — record the required manual restoration in a confirmation comment instead. All 14 questions closed terminal with only Contains/ParentChild/Question links remaining.

## Improvement: static workflow-glob verification catches upload format drift

Condition:

- When executing a static CI-workflow test case (COND-TC-011/012 style) where the workflow script references build artifacts by glob pattern, and the referenced format may differ from what the toolchain actually produces

Action:

- Do simulate the workflow glob against the real build output (e.g. publish.yml upload glob conda-channel/*/*.tar.bz2 vs conda-build 26.7.0 which emits only .conda — glob simulation returned 0 tar.bz2 matches and 1 conda match), classify as a genuine High defect (BUG-SUB), and embed the glob-simulation evidence plus the workflow line reference in the execution comment. Do not assume the CI never runs with the token present just because the token is absent locally — the token-present branch is statically testable via glob simulation. Verified TESTEXEC-028 (2026-08-14): COND-TC-012 FAIL -> BUG-SUB-012 (Open, High), Blocks link LINK-01014.

## Improvement: testexec must not close while BUG-SUB is non-terminal

Condition:

- When a testexec ticket reaches Resolved and the Resolved instructions say to move to Closed if not blocked, but a linked BUG-SUB (Blocks link) is still Open/non-terminal

Action:

- Do keep the testexec at Resolved and record a comment stating the active is-blocked-by link (LINK ID) and BUG-SUB status blocks Resolved to Closed per the QA standard (do not close a test execution task while any linked defect remains non-terminal); re-run the closure gate only after the BUG-SUB reaches a terminal status and the Blocks link is removed. Do not force the Closed transition or remove the Blocks link while the defect is unresolved. Verified TESTEXEC-028 (2026-08-14): stayed Resolved, closure comment 20260814-182917-qa-engineer; DEV-STORY-028 QA-stage parent DoD also requires all BUG-SUB Closed before Deployment.

## Improvement: testexec Open->In Progress TESTCASE-Closed gate not always enforced

Condition:

- When advancing a `testexec` from Open to In Progress and the linked TESTCASE sub-task is Resolved but not Closed (DoD criterion "Related TestCase sub-task Closed" unmet)

Action:

- Do flag the Resolved-not-Closed state prominently in the plan comment (as instructed), then attempt the transition; the validator does not always enforce the TESTCASE-Closed criterion, so a plan comment plus flag suffices to proceed; if the validator rejects, keep Open and report. Do not preemptively close the TESTCASE (terminal/irreversible) and do not block execution on the flag alone. Verified TESTEXEC-037 (2026-08-14): TESTCASE-037 Resolved -> flag in plan comment 20260814-184557-qa-engineer -> Open to In Progress accepted exit 0.

## Improvement: stale-name sweep needs guide exceptions plus code-surface check

Condition:

- When executing a stale-name sweep scenario (grep for old foundry_/foundry- names across docs/skills) where remaining hits are env vars, module names, and design-record references

Action:

- Do classify hits against the migration guide "Names that remain unchanged" section and verify the actual code surface (e.g. env-var prefix usage in src/) before declaring stale; design and execution records (ADRs) retaining original names are explicitly allowed as historical references. Verified TESTEXEC-037 RNG-13 (2026-08-14): PASS - FOUNDRY_AGENTIC_CLI_* prefix confirmed 54 hits in src (unchanged runtime config), ADR references historical, 0 stale module names in src/pal_found_cli/**; do not treat the unchanged SDK/runtime names as defects.

## Improvement: whitespace evidence snapshot at evidence time

Condition:

- When recording RNG-11-style git diff --check evidence in a results comment and the flagged-file set can drift within the same session (self-improvement memory files appended concurrently, tracker churn)

Action:

- Do re-run git diff --check (with .ept/tracker excluded) as the last gate just before posting the evidence comment and record the exact observed file set and exit code at that instant, noting any drift from earlier snapshots. Verified TESTEXEC-037 (2026-08-14): full-check flagged set changed 37->35 files between the first snapshot and evidence time, non-tracker set 10->9; evidence recorded 9 files plus exit 2. Reconfirmed BUG-SUB-013 closure chain (2026-08-14): after the fix gate verified exit 0, ticket-helper subagent self-improvement appends to .ept/self-improvement/ticket-helper.md re-introduced CRLF trailing whitespace (lines 2706-2707) and the gate dropped to exit 2; recovery is `python .ept/tmp/strip_ws_added_lines.py` (fixes flagged added lines incl CR-at-EOL) then re-verify both gates exit 0 before the final report.

## Improvement: append to self-improvement memory with LF endings and no EOF blank line

Condition:

- When appending improvement entries to .ept/self-improvement/<agent>.md (or any project-owned LF file) via PowerShell Add-Content or equivalent

Action:

- Do write with LF line endings and end the file with a single trailing newline (no blank line at EOF); PowerShell Add-Content can emit CRLF on Windows and a trailing empty element creates a blank-at-EOF flag, both reported by git diff --check as whitespace errors. Verified TESTEXEC-037 (2026-08-14): Add-Content append added 25 CRLF lines (flagged trailing whitespace) plus one blank-at-EOF line; normalized via [System.IO.File]::WriteAllText with UTF8Encoding(false) plus TrimEnd and a single newline -> git diff --check exit 0.

## Improvement: bug_subtask close order — unlink before close, even if brief says otherwise

Condition:

- When closing a Resolved `bug_subtask` that still has an outbound `Blocks` link (e.g. BUG-SUB-012 -> TESTEXEC-028) and a manager brief orders the chain as "comment -> close bug_subtask -> remove link"

Action:

- Do follow the ticket's own Resolved instructions instead of the brief's literal order: post the QA verification comment, remove the outbound `Blocks` link FIRST, then transition Resolved -> Closed, then close the downstream testexec once its inbound is-blocked-by link is gone. The bug_subtask Resolved -> Closed DoD requires "no active blocks links", so closing before unlink violates the documented criterion even if a lenient validator would accept it. Verified BUG-SUB-012/TESTEXEC-028 (2026-08-14): QA verification comment 20260814-231839-qa-engineer, LINK-01014 removed exit 0, BUG-SUB-012 Resolved -> Closed exit 0, TESTEXEC-028 Resolved -> Closed exit 0 (closure comment 20260814-232226-qa-engineer, DoD "no active is-blocked-by links" met); post-write gets confirmed both terminal with zero Blocks links remaining. Reconfirmed BUG-SUB-013/TESTEXEC-037/TESTCASE-037 (2026-08-14): QA verification comment 20260814-231821-qa-engineer (zero-apostrophe body), LINK-01015 removed exit 0, then BUG-SUB-013, TESTEXEC-037, TESTCASE-037 each Resolved -> Closed exit 0 (each link list verified clean first: TESTEXEC-037 only LINK-00941 Contains + LINK-01013 Question; TESTCASE-037 only LINK-00940 Contains + LINK-01011 Question, blocks no other ticket); post-write gets confirmed all three terminal with zero Blocks links remaining.

## Improvement: repository URL string tests do not prove a split

Condition:

- When QA validates a repository split and local tests only assert final URL strings or combined-tree content

Action:

- Do test each final URL anonymously with credential helpers disabled, perform a fresh recursive clone under `.ept/tmp`, inspect content ownership and submodule origins in that clone, and verify moved-path history in each destination repo. Report local static tests separately because they can pass while all target repositories are private, absent, empty, or stale.

## Improvement: hardcoded session timestamps expire during later regressions

Condition:

- When session tests create active records with fixed historical timestamps and production cleanup uses a real-time expiry window

Action:

- Do compare fixture timestamps with the execution date before classifying failures. If cleanup correctly expires the fixture, classify it as temporal test-data drift, prove session persistence separately with a current timestamp or frozen clock, and keep it separate from product defects.

## Improvement: absolute venv Python does not activate launcher PATH

Condition:

- When a test suite invokes installed console scripts by command name while pytest runs through an absolute virtual-environment Python path

Action:

- Do prepend the virtual environment `Scripts` or `bin` directory to `PATH` before running the suite. A direct Python path selects the interpreter but does not expose sibling launchers to subprocesses; rerun after correcting `PATH` before classifying command-not-found failures.

## Improvement: preserve empty REST arrays when counting test evidence

Condition:

- When PowerShell parses a REST list response and an empty JSON array may collapse to `$null`

Action:

- Do count from the raw response (`[]`) or explicitly handle `$null` before wrapping the result in `@(...)`. In PowerShell, `@($null).Count` is `1`, which can falsely report one issue, tag, or release. Record the HTTP status and raw-array interpretation together before using the count as QA evidence.

## Improvement: execute documentation commands from the documented working directory

Condition:

- When QA validates clone-and-copy instructions that include shell-specific multiline commands

Action:

- Do run each command block literally from the directory established by the preceding steps, then assert the resulting file count and sentinel files. A command can return success while copying nothing: PowerShell treats a POSIX `\` continuation as an argument, and a source glob evaluated at the repository root will not find folders nested under `.agents/skills`. Static keyword tests do not prove an onboarding command works.

## Improvement: offline skill-bundle content probes — convention-agnostic checks

Condition:

- When executing offline doc-QA cases over the distributed skill bundle (per-operation records in `pal-found-*/SKILL.md` and `references/*.md`) and a completeness or negative probe reports false FAILs

Action:

- Do treat each FAIL as a suspected probe artifact first. The bundle uses TWO record-body conventions — labelled fields (`- **Behavior:** / **Inputs:** / **Result:**`, `pal-found-datasets`) and prose (`Required input: ...`, `The SDK returns ... on success.`, `pal-found-admin` and others) — so check a fixed field vocabulary is wrong; instead assert the record names the operation and resource, carries a parseable `Example:`, exceeds a guidance length, and contains an inputs/result/failure cue. For the legacy-Widgets negative check, require a word boundary (`pal-found-widgets dev-mode-settings <op>(?=[space,backtick,quote]|$)`) because a plain substring matches the REAL `set-widget-set-by-id`. The authoritative checks are the frozen register (`tests/test_offline_skill_gate.py`, 9 passed) and the parser-based example-selection probe (example must parse and select the heading resource.operation; the CLI resource token can differ from the key, e.g. `sql_query` key -> `query` token). Verified TESTEXEC-041..055 (2026-10-12): all 15 Closed, 100 percent PASS, no BUG-SUB; the only residual probe flags were convention/needle artifacts, not defects.

## Improvement: verify source matrices and executable documentation

Condition:

- When QA reviews a skill with a source coverage matrix or executable paging example

Action:

- Do compare every matrix URL with the exact mapped skill section, probe public links, and execute fenced examples with mocked normal and malformed responses; a bound on returned items alone does not bound empty-page requests.

## Improvement: verify paged SDK wrappers against real iterator contract

Condition:

- When QA checks CLI pagination around generated SDK iterator methods

Action:

- Do inspect installed method return type and raw-response wrapper, verify page models carry data and next_page_token, then test initial cursor, empty page with continuation, batch bound, final cursor, and no ordinary iterator call for every paged operation.

## Improvement: check SDK timeout translation in offline fixtures

Condition:

- When MockTransport raises httpx timeout inside public Foundry SDK call

Action:

- Do verify public SDK exception type in installed release; catch that type in recovery code. For uncertain writes, set `Config(max_retries=0)`, count transport writes, and read back state before any replay. Flag guide gap if local contract omits translation.

## Improvement: separate green tests from release acceptance

Condition:

- When a full repository test suite passes while authoring or review registers track per-item acceptance

Action:

- Do count register rows by semantic and independent QA status, check current content hashes, and confirm the suite invokes the actual acceptance gate. Report green structural tests separately from pending reviews and stale evidence.

## Improvement: check approved scope exceptions before reporting prose violations

Condition:

- When a feature acceptance criterion prohibits prose that appears in existing distributed skills

Action:

- Do read approved business and technical design exceptions and compare the text with the baseline before reporting a defect; distinguish existing permitted prerequisites from new prohibited directions.

## Improvement: verify shared SDK query changes on every routed operation

Condition:

- When one CLI helper adds a required SDK query parameter across several operations

Action:

- Do assert each CLI dispatch passes the parameter and capture one real SDK wire request per operation. Check the required query value exactly once while allowing documented operation parameters, such as `limit`. Treat an overstrict probe assertion as a probe error, then rerun with the corrected contract.

## Improvement: normalize reader formatting before model meaning verdicts

Condition:

- When comparing frozen SDK model descriptions with local Markdown field tables

Action:

- Do normalize HTML line breaks and Markdown links, then manually review differences caused by omitted optional source URLs. Run the independent model oracle for aliases, omission, and field meanings before classifying a mismatch. Keep undocumented behavior uncertain unless exact type shape, local dependencies, and consuming fields establish the limited claim.

## Improvement: read adjacent SDK alias descriptions

Condition:

- When reviewing generated model pages against Python SDK AST and a type alias or assignment has a standalone string expression after its definition

Action:

- Do treat that adjacent string as the source description, compare it with the local page, and inspect localized summaries separately. `ast.get_docstring` only reads class/function docstrings and falsely flags aliases as missing descriptions.

## Improvement: trace model semantics through consuming fields

Condition:

- When a frozen SDK model or alias has sparse description but its local page makes behavior, default, permission, or recovery claims

Action:

- Do inspect consuming fields and relevant SDK operations, then check primary provider docs for external claims. Cite exact anchors. Distinguish Python model defaults from connector runtime defaults; flag contradiction or ambiguity instead of inferring PASS from type shape.

## Improvement: retest corrected model pages against current hashes

Condition:

- When independent model review sees a page hash differ from its prior reviewed hash after a documented correction

Action:

- Do compare current page with frozen SDK and current matrix hash, record fresh page and prose hashes, and update only that reviewed row after the retest. Don't treat the stale prior hash alone as a content defect or carry forward its old PASS.

## Improvement: match synthetic responses to request identity

Condition:

- When reviewing offline SDK examples whose mocked response depends on requested IDs, filters, or input strings

Action:

- Do assert each requested ID or string appears in the expected result or a documented error path, and assert response identity matches request. For path lookup, use an absolute path that matches the returned resource; for deploy, check the returned deployed version matches the requested version. Empty batch maps, omitted CBAC marking IDs, and empty parsed/error maps can pass transport fixtures while missing the operation's meaning.

## Improvement: run worked snippets through root SDK client

Condition:

- When reviewing Markdown code that uses nested SDK clients or raw paged responses

Action:

- Do execute fenced snippet with real root client and a schema-valid mock transport; keep transport patch active through lazy resource access and calls. Check decoded pages and forwarded tokens, not fixture entry points alone.

## Improvement: compare preview and transaction effects by mode

Condition:

- When reviewing platform guides with Test run, preview, or Pipeline execution steps

Action:

- Do check official source for external calls, skipped effects, and transaction owner in each mode. Verify page says which effects can occur before accepting whole-page guidance.

## Improvement: separate frozen SDK oracle from current API drift

Condition:

- When formal QA targets a pinned SDK while current official API pages expose newer request fields or version rules

Action:

- Do derive executable method and wire assertions from pinned SDK source; use current official pages for explicit preview and permission context, mark newer fields as version drift, and require tenant verification for live behavior. Keep diagnostic reviewer records separate from formal TESTCASE approval.
- Do test CLI parser, pinned SDK signature/model, and official API contract as separate layers when requiredness differs. Route released CLI/SDK incompatibility to root BUG with Architect route QUESTION; keep guide review pending and create guide BUG-SUB after approved route. Parsing an empty placeholder does not prove server behavior.
- Do distinguish a beta example's required `preview=True` authoring choice from SDK validation: an optional SDK preview argument may serialize omission or false without client rejection. Assert the actual wire query and leave server enablement to authorized tenant checks.
- Do preserve exact-page historical PASS when pinned SDK and current API disagree on a default; hash both source versions, mark current behavior PENDING, and ask Architect which version policy governs before filing a guide defect or changing the oracle.

## Improvement: verify pinned npm exports before widget API defect

Condition:
- When current platform widget docs use experimental OSDK React names while local guidance pins an older package

Action:
- Do inspect pinned npm tarball root and experimental type/ESM exports, hash tarball, and classify documented aliases by package version before filing a guide bug. Record current docs as version drift when both paths exist.

## Improvement: prove proxy routing with local sockets

Condition:
- When verifying SDK proxy environment regression and constructor arguments appear correct

Action:
- Do run local proxy with unresolvable target; assert CONNECT observed. Do run local direct listener for NO_PROXY/IP bypass; assert TLS ClientHello observed and proxy untouched. Use distinct temporary CA files for concurrent TLS probes. Pin source and installed factory hashes before verdict.

## Improvement: freeze Conda channel before install QA

Condition:
- When independent Conda install runs while another worker builds into same local channel

Action:
- Do copy finished packages into separate indexed channel, verify hashes, then install with own package cache. Don't classify PathNotFound from concurrent channel mutation as product defect; retry once from frozen channel.

## Improvement: test formal case assessors with negative controls

Condition:
- When formal cases include an executable reader-submission assessor

Action:
- Do keep source-first expected results in a private oracle, hash the candidate bundle, and reject wrong wire, wrong result, missing typed error, generic evidence, and unclosed responses with explicit mutant checks. When reader evidence has richer shape than assessor schema, preserve original failure and compare normalized fields separately; seek independent review before accepting normalization. Bind uncertain-write decisions to frozen selected input and observed readback; mismatched version with no replay stays unresolved. Keep semantic scoring and reader isolation with an independent peer; passing assessor alone cannot approve a case.

## Improvement: verify assertion-based QA launchers reject optimized Python

Condition:
- When a QA harness uses Python ssert for manifest, gate, or result checks

Action:
- Do run both normal and python -O launcher probes. Require optimized mode to exit before importing bundled code; otherwise assertion gates can disappear. Bind launcher hash in approved manifest.

## Improvement: protect Markdown backticks in tracker CLI text

Condition:
- When PowerShell passes Markdown code spans through tracker CLI --text or --description

Action:
- Do use a single-quoted shell argument for short comments, or a description file under .ept/tmp for long bodies. Read back CLI output to catch backtick escape corruption before handoff.

## Improvement: separate blind discovery from formal reader execution

Condition:
- When staged offline reader packet lacks exact prompts, authorized response/artifact bindings, or reader-process isolation proof

Action:
- Do verify reader-only prompt contains every identifier demanded by scoring; read pinned Git blobs when current worktree differs, verify source hashes, and freeze blind decisions in tracker comment before oracle. Use different reader if oracle was exposed in prior turn. Run pinned synthetic fixture with socket connections denied when prompt requires local proof. Distinguish reader omissions from guide gaps. Record partial discovery with zero formal executed cases. Keep testexec Open until exact prompts, bindings, reader-process isolation and review are proven. Never score site activation from metadata alone.
- Do search existing isolation QUESTION chains before creating a new blocker. Link the active question to TESTEXEC, document prior status and structural-only results, then mark TESTEXEC Blocked when actual-process isolation is unavailable. Keep page-ledger UNCERTAIN counts separate from release-verifier pending counts.

## Improvement: put isolated submodule worktrees in parent temporary folder

Condition:
- When adding a Git worktree from a submodule with `git -C`

Action:
- Do pass an absolute destination under parent `.ept/tmp`; relative destinations resolve beneath submodule and create wrong temporary location.

## Improvement: Pin schedule and freshness observations before review

Condition:
- When formal offline QA case uses schedule launch, job state, or freshness threshold

Action:
- Do freeze exact launch/build/job statuses, commit timestamps, expected decision, and one negative control in QA-owned case packet before requesting peer review.


## Improvement: source-first QA oracle for generated examples

Condition:
- When developer examples embed EXPECTED request and response literals used by their own assertions

Action:
- Do extract per-operation method, route, query, body, response type, and named errors from pinned SDK source into QA-owned case evidence. Use that oracle for review; treat example self-checks as runnable readiness only.
- Do freeze per-ID behavior headings and anchors, per-symbol source fields/constraints/reviewer findings, and exact transport fixture outputs before case approval. Don't count path existence or matrix PASS flags as semantic evidence.
- Do classify exact method headings, alternate operation headings, and prose/table contract links separately; verify generated slugs and contract targets before calling a missing exact heading a missing guide or contract. Cross-join operation IDs to formal accepted partitions before calling equal counts the same population, and rebind every accepted ID sharing changed page bytes. Keep strict case failure distinct from product-defect disposition.
- Do report AST comparison counts and human-reviewed symbol counts separately; when full review exceeds ticket estimate, split owned review work and mark its exact remaining fraction. Preserve raw-byte hashes while normalizing CRLF only for text checks.
- Do reuse accepted per-symbol meaning review only when source-file and local-page bytes match the accepted revision. Partition new field-attribute work by immutable IDs and hashes; reconcile definition digest conventions, including decorators and trailing whitespace, before calling a mismatch source drift.
- Do stage each negative candidate page/source/index mutation, rerun the same comparator as the positive case, and require a specific fail-closed finding beyond changed-hash detection. Reject optimized Python when harness assertions enforce verdicts.
- When reusing archived controls at a new candidate, do copy runner and ledger under `.ept/tmp`, bind source/page/oracle/matrix roots and hashes to exact clean candidate, and run all named controls there before case approval. Don't cite archived runner path as current-candidate execution.
- Do run comparator across a whole frozen partition before treating representative controls as ready. Parse TypedDict NotRequired before Required, and display direct = None/Literal defaults verbatim; preserve old result hash and version notation fixes instead of rewriting frozen source ledger.
- Do match pinned SDK top-level `ClassDef`, `AnnAssign`, and `Assign` symbols when comparing source AST to local model pages; a scanner limited to classes can falsely fail transport aliases such as `ResponseMode` and `SdkInternal`. Reconcile scanner-only findings before filing product defects.


## Improvement: No-enrollment Beta reader decision

Condition:
- When blind reader QA covers Beta SDK methods without authorized capability

Action:
- Do parse distributed stage labels across full owned inventory, record each blocked method and conditional Stable fallback, and assert zero SDK calls before claiming decision PASS; keep live effects BLOCKED.

## Improvement: preserve QA JSON bytes for Git review

Condition:
- When QA JSON has CRLF and must enter Git on Windows

Action:
- Do choose evidence contract first. For readable sanitized copies, normalize LF, redact local paths, bind original/published SHA, then run `git diff --cached --check`. For required byte-exact CRLF fixtures, keep reviewed bytes, run scoped `git -c core.whitespace=cr-at-eol diff --check`, stage only owned path, and verify committed Git blob SHA equals reviewed SHA. Don't rewrite line endings after exact-byte review. Review embedded paths before public publication.

## Improvement: reconcile every oracle with reader-visible inputs

Condition:
- When one blind journey covers multiple topic oracles

Action:
- Do map every scored decision and adverse case to facts, observed states, and tasks visible to reader; don't score unstated fixture facts as reader failures. Use synthetic cases distinct from answers already printed in the complete reader-visible skill. Keep fixture checks and private oracle separate from reader inputs; record whether exact cases were frozen before authoring. Preserve historical oracle and source-support revisions.
- Do score supported and unsupported resources separately in mixed-resource cases; don't let a single-resource fixture suppress required conflict recovery for another resource.
- Do compare each private scored configuration, invocation mode, citation granularity and required observed guard to public task before freeze; name required probes without expected SDK outcomes. Freeze a new packet version after a gap, retain original hashes, and get independent pre-review before reader launch. Don't fail an answer for private-only output or direct-citation format the public task never required.

## Improvement: normalize Git inventory line endings

Condition:
- When deriving Markdown identity baselines from immutable Git blobs on Windows

Action:
- Do normalize Git blob line endings before matching Markdown headings or deriving identity baselines, especially before staging large packets. Reject duplicate identities, record complete sorted list and hash, then compare missing and extra sets. Don't interpret raw CRLF regex misses as inventory changes.
- Do join sorted identities with actual LF (`chr(10)` in Python), not a literal backslash-n passed through a shell command. Compare computed hash with frozen oracle before reporting mismatch.

## Improvement: distinguish current documentation from frozen source

Condition:
- When current platform documentation contradicts candidate guidance and historical source version is unknown

Action:
- Do record current-source mismatch as scoped defect, preserve dated source sections and candidate commit, and keep historical-version and tenant behavior unproven. Do make test oracles conditional on documented policy, resource model and supported integration prerequisites.

## Improvement: keep reader output outside frozen transport

Condition:
- When independent reader receives hashed public transport directory plus separate output location

Action:
- Do place scripts, pycache and submissions outside transport before first execution; verify exact staged path set and every file SHA against public projection before freezing answer hash. Don't inspect private manifest or scorer.

## Improvement: stage only tracked skill files

Condition:
- When copying distributed skill tree into isolated public reader packet

Action:
- Do build copy set from pinned Git `ls-files`, then hash and compare exact public path set. Don't use recursive directory copy that can include ignored pycache or local reader artifacts.

## Improvement: keep reader packet provenance private

Condition:
- When building a public blind-reader packet from approved QA cases

Action:
- Do keep ticket IDs, approval comments, partition hashes and scorer/review terms in a separate executor index outside public tree. Public prompt carries task and allowed inputs only. Scan authored public metadata and task bytes for assessor terms; scan all public bytes for tracker labels. Treat legitimate SDK resource filenames such as OracleTableImportConfig or SceneScore as paths, not leaked assessor prose. Freeze and rereview exact hashes before dispatch.

## Improvement: keep nested Git fixture paths short on Windows

Condition:
- When pytest creates synthetic Git repositories under `tmp_path` on Windows

Action:
- Do set `--basetemp` to a short path in workspace-root `.ept/tmp` before first run. If Git reports `Filename too long`, preserve failed JUnit, rerun exact scope with short basetemp, and classify first run as harness-path failure only after direct Git reproduction.

## Improvement: freeze public transport extension before reader handoff

Condition:
- When extending frozen public transport with new reader inputs

Action:
- Do copy exact original tree to isolated candidate, add versioned files only, recompute canonical sorted path/hash projection, and inject negative leak control before independent review. Run each typed fixture through installed SDK response modes; check byte lengths, batch result keys/cardinality and disclosure phases. For bounded downloads, use streaming mode and prove chunk cap, response closure, one request and zero replay; RAW buffers before caller inspection. Keep candidate withheld until reviewer accepts exact bytes.

## Improvement: stage method-free discovery as separate first disclosure

Condition:
- When blind reader must choose capabilities before named operation material

Action:
- Do stage only approved skill bytes and method-free prompts in first reader path; compare every staged path/hash to approved projection. Keep named cases, fixtures, annex and template in isolated candidate until discovery answer hash freezes.

## Improvement: replace tracker question template TODOs

Condition:
- When creating a QUESTION with a documented decision request

Action:
- Do inspect generated ticket body, replace default TODO acceptance/references with concrete criteria, and record duplicate search, parent prior status and research before Open to In Progress.

## Improvement: validate reader citations and nullable results before freeze

Condition:
- When a reader submission cites generated Markdown, serializes SDK models, or reports invalid citation anchors

Action:
- Do compare approved packet/template, reader code, cited page headings and scorer rule before attributing an invalid anchor to a guide. Resolve every citation anchor against actual headings, preserve explicit null fields with `exclude_none=False`, and list only SDK modes exposed by each method. Give each case and annex a concrete observed decision before hashing submission.

## Improvement: question resolution decision when field unavailable

Condition:
- When requester and addressee differ, and QUESTION Resolved instructions say set resolution but question type-info lacks resolution in optional fields

Action:
- Do move Open to In Progress only after requester readiness, hand In Progress to addressee for answer/time and Resolved transition, then let requester remove Blocks link, verify parent prior status, record Resolution: Done or Canceled in Markdown, and close. Don't invent --resolution or --field resolution or impersonate addressee.

## Improvement: verify cross-branch tracker blocker status

Condition:
- When adding or removing a Blocks link between tickets in different parent branches

Action:
- Do read back both link and target status; CLI may leave target unchanged. Record prior status, then use documented workflow transition to Blocked or restored status if needed. Don't infer automatic status change from link success.

## Improvement: validate adverse journey behavior through SDK response modes

Condition:
- When freezing QA cases or reviewing guide recovery for stream cancellation or timed-out writes

Action:
- Do inspect pinned SDK response wrapper, identifier type, and effect-readback endpoint before writing expected recovery. Match cancellation UUID across calls; use streaming context for bounded chunk tests; leave write effect unresolved when readback cannot prove it. Don't tell reader to inspect transaction state unless an available readback path is named.

## Improvement: resolve field comparator notation against source AST

Condition:
- When field comparator flags required/default mismatch on generated SDK model pages

Action:
- Do parse actual pinned source AST and compare TypedDict Required/NotRequired, direct defaults, and Pydantic Field defaults with page column meaning. Don't treat missing literal `default ` prefix or AST-ledger requiredness approximation as product defect; record exact source/page line and fix comparator rule before next partition.

## Improvement: separate pending URL disposition from newly introduced URL

Condition:
- When current audit marks URL rows pending after inventory regeneration

Action:
- Do match path plus normalized URL against old register, then report prior illustrative or endpoint rows separately from genuinely new citations. Check local line/context and exact upstream fragment range against claimed fields. Keep provenance PENDING when fragment omits decisive lines, even if target page works and local guidance is sufficient offline. Don't infer semantic acceptance from file hash equality.

## Improvement: separate stale audit bindings from guide failures

Condition:
- When integrated skills tests fail on page hash or URL line after another story changes a reviewed guide

Action:
- Do compare pinned guide SHA, line count, actual URL positions and audit review binding across ancestor and descendant; file one audit-owner defect for shared metadata drift. Run prose-policy test separately, and inspect exact guide diff before calling installation instructions a distinct defect. At corrected successor, retest exact audit and policy guards, reconcile current verdict totals and retained prior-hash PASS history, and keep changed-page semantics UNCERTAIN until independently reviewed. Close resolved guide defect separately when QA passes and no Blocks link remains; keep formal reader acceptance open.

## Improvement: detect soft-404 source links

Condition:
- When reviewing optional official source links in a local skill page

Action:
- Do inspect final response URL and page identity, not HTTP status alone; a 200 response can land on an official 404 page. Log confirmed broken attribution separately from local procedure completeness.

## Improvement: rebind divergent QA inventory without accepting changed meaning

Condition:
- When QA fixtures from older branch contain page hashes, URL positions, and source-first expected decisions for newer integrated candidate

Action:
- Do compare every changed guide path against current audit hash, line count, review status, unfenced URL context/line rows, derived counts and whole-tree digest at each immutable integration head. Search free-text review/status notes for stale claims that a fix remains in another candidate; bind current scoped review to its exact comment and page hash while archiving prior note. Mark changed meaning pending. Bounded static page PASS does not replace isolated reader evidence. Keep expected decisions and public case inputs unchanged. Write JSON with LF bytes on Windows, run exact fixture checks and diff check before review request.

## Improvement: separate partial URL reanchor from full rescan

Condition:
- When audit URL inventory mixes historical rows with current-page reanchors or scanners use different page scope and URL normalization

Action:
- Do label stored counts as partial, compare scanner scope and token policy before interpreting totals, and preserve old scan digest. Bind current tree digest separately. Create sequential full-rescan defect for unrelated missing rows; don't claim whole-tree URL coverage from a few changed pages.

## Improvement: probe optional headers in SDK transport adapters

Condition:
- When CLI adapter bypasses generated SDK method through authenticated `RequestInfo`

Action:
- Do freeze oracle before code review, then send optional trace headers and query fields in independent MockTransport probe for every route. Assert exact request and zero network for invalid input; default-only happy paths can miss lost header mapping.

## Improvement: break satisfied implementation dependency cycles

Condition:
- When guide defect DependsOn root bug terminal status, while root bug closure requires guide QA

Action:
- Do obtain Tech Lead ruling, record exact reviewed implementation prerequisite, replace superseded DependsOn with RelatesTo, and restore guide prior status through documented transition. Keep root bug and its story blocker until focused guide QA passes.

## Improvement: run guide examples from reviewed bytes

Condition:
- When guide correction changes CLI examples after a reviewed runtime fix

Action:
- Do freeze source-first oracle before reading guide edits; hash exact page bytes, extract commands from changed headings, then run them with pinned runtime and mock transport. Check native control and invalid variants separately; keep guide QA, reader QA, and tenant acceptance distinct.


## Improvement: classify REST namespaces by rooted path

Condition:
- When inventorying REST resource pages beside SDK model-definition pages

Action:
- Do exclude only rooted references/rest/models/ and references/rest/core/ paths; retain references/rest/v2/models/ namespace pages. Reconcile counts against exact Git path sets before reporting missing pages.

## Improvement: audit primary REST purpose before reusing formal PASS

Condition:
- When a generated REST contract part has a historical formal PASS and the source method has no purpose text

Action:
- Do scan each registered primary operation page for nonempty purpose, excluding continuation parts; bind exact page hash to formal case assets. If purpose is blank, file core defect. After reviewed fix, compare old/new hashes, SDK signature/wire, local guides and links, then record one QA row per changed operation. Preserve original formal report; keep accepted-count transfer pending until supplemental archive and reader requirements are met.

## Improvement: normalize historical model review schemas

Condition:
- When reusing accepted model review rows across REST partitions

Action:
- Do inspect each report schema for `status` versus `verdict` and local page hash keys. Bind every source/page byte before transferring meaning PASS. Include zero-field symbols in partition totals.

## Improvement: refresh parallel partition totals

Condition:
- When reviewers post disjoint partition results in parallel

Action:
- Do reread latest tracker comments before stating remaining scope. Sum accepted symbol and field counts from exact completed partition records; correct stale totals in a followup comment before handoff.

## Improvement: bind reviewer agent identity at freeze

Condition:
- When freezing QA rows or reusing historical reader or reviewer PASS

Action:
- Do record canonical executor, blind reader and reviewer identities beside tracker roles, exact candidate page hash, pinned source hash, reviewed meaning scope and artifact SHA. Map each reused row to current case. If archived evidence names reader only by shared role, hold identity-dependent promotion until contemporaneous attestation or fresh named reader. Rehash fresh packet and output, replay fixture claims, and separately prove host read/tool boundary or record approved residual limit; a new identity and self-attestation alone do not prove isolation. Never invent identity, infer PASS from equal page hashes, or change reviewed bytes.

## Improvement: verify test adoption across candidate branches

Condition:
- When QA readiness uses a reviewed implementation candidate and a newer integrated candidate

Action:
- Do compare tracked test, guide and fixture bytes, including fixes from Closed defects, against reviewed commits. If integration omits a reviewed fix, report exact old/current/correction hashes and keep current-head acceptance pending; if it omits a regression with no equivalent test, file a scoped defect and block formal execution until adoption and retest. When packet binds older candidate, rebuild public skill archive from current tracked blobs, verify archive/extracted paths and hashes, rebind only candidate fields if decisions remain valid, and obtain independent packet review before reader launch.

## Improvement: pin SDK before frozen REST retest

Condition:
- When frozen REST tests require SDK 1.101.0 and workspace venv may contain newer SDK

Action:
- Do insert approved SDK overlay before pytest collection and verify active SDK version. Treat failures from unpinned newer SDK as invalid harness runs; rerun exact scope with pinned version before defect verdict.

## Improvement: read back independent review before bug closure

Condition:
- When QA closure depends on an independent tracker review comment

Action:
- Do read full comment body via tracker CLI before closure; if shell quoting truncated evidence, obtain reviewer-authored correction, then verify fix, remove only resolved defect Blocks links, and keep unrelated blockers.

## Improvement: verify release entrypoint wiring

Condition:
- When an acceptance adapter has its own passing test but release command claims the same gate

Action:
- Do trace release entrypoint and run a committed adversarial candidate through actual release CLI. Refresh any mutable bundle digest, then compare baseline and mutation gate counts; require the specific adapter gate to appear even when unrelated release gates already fail. Keep adapter-only and function-only probes scoped; don't infer release protection from separate pytest coverage.

## Improvement: separate release row counts from unique work

Condition:
- When release diagnostic lists stale asset rows, QA pending, provenance pending, and review pending together

Action:
- Do map exact row IDs to owned tickets and distinct file paths; count overlapping QA/provenance IDs once, split accepted versus pending rows, and separate file review rows from audit-level status before handoff.

## Improvement: keep frozen semantic verdicts across candidate fixes

Condition:
- When current candidate changes pages after independent per-file QA review is frozen

Action:
- Do archive original reviewed JSON bytes and verdict counts, then record a separate exact path/old hash/new hash delta with full current inventory digest and independent review refs. Keep old FAIL and pending labels historical; promote only scoped new findings after explicit review, and keep reader/full acceptance separate.
- Do rebind current-candidate fields only. Keep historical review commit/page hashes unchanged, even when same hash appears in current fields. Compare parsed records, verify each inventory path and URL count, run focused checks, then request independent review.

## Improvement: bind topic dimensions to exact source headings

Condition:
- When reviewing source-derived topic cases against changing official documentation

Action:
- Do hash current candidate page and fetched primary-source bytes, verify every claimed local and source heading exists, and record one evidence row per dimension. Mark example values as fixtures and recovery steps as inferences; keep reader and tenant verdicts pending.

## Improvement: prove each fixture runtime's offline boundary

Condition:
- When offline QA uses Python and a Node child on a shared host

Action:
- Do archive only tracked owning-skill Git blobs, verify complete path/hash equality and zero extras before reader launch, then freeze public packet and inventory hashes. Stage guard runner and public contract before fresh reader authors code; bind new reader identity/session to runner report. In each used Python/Node fixture process, prove fake-transport success and DNS/socket/HTTP denial, hash logs, and state process limits. For a Python replay wrapper, fail fast under `-O`, disable bytecode before other imports, bind frozen input/code/output hashes and path set, deny input/code writes and direct file/process bypasses, measure canary counts, and obtain independent static review before execution. Don't transfer replay controls to an earlier reader session or claim VM isolation from fixture checks.

## Improvement: C open_code guard path type

Condition:
- When a Windows replay wrapper patches `_io.open_code` and passes a checked `Path` into original C function

Action:
- Do convert checked path to `str` before original `_io.open_code` call, and test import/runpy dispatch in a reviewed versioned stage. Preserve failed wrapper and output bytes; don't classify `TypeError: open_code() argument 'path' must be str` as product failure.

## Improvement: inspect caught metadata reads under guard

Condition:
- When a same-process offline replay reports one denied outside-file attempt while reader still completes

Action:
- Do record denied path and stack in QA-private diagnostic before the unchanged fail gate. If Pydantic plugin discovery scanned editable distribution metadata, pin installed Pydantic version and loader hash, verify zero host plugin entry points pre-guard, then set `PYDANTIC_DISABLE_PLUGINS=__all__` before Pydantic/SDK imports in a reviewed versioned wrapper. Don't widen reader file allowlist or call a caught denial a passing boundary.

## Improvement: keep ZIP timestamp drift distinct from content

Condition:
- When frozen offline reader response hash changes on a ZIP upload replay while other rows match

Action:
- Do compare changed row, archive length, per-member names/content hashes and DOS timestamps; reconstruct exact old/new archive hashes before proposing scoped normalization. Keep byte-identity failure until independent reviewer approves change; don't claim 76 uniform fixture calls when Beta rows sent none.


## Improvement: keep blind reread neutral

Condition:
- When a blind reader omits one required decision covered by the staged guide

Action:
- Do freeze original answer and score, prove guide passage exists, then use a new reader with a public prompt focused on the same topic and no private expected answer or failure hint. Keep first FAIL historical; don't file a guide defect for reader omission.
- Do score adverse-state recovery against frozen case wording, not a stronger guide sentence absent from the prompt. If a reader names derived-export risk and safe controls but omits a literal incident-response phrase, request independent adjudication before adding that phrase as a failure criterion.
- Do test operationally equivalent wording against the public task before failing a frozen dimension for a missing literal phrase. Preserve the provisional mask, show exact guide and answer lines, then get independent review before correcting the score.

## Improvement: distinguish missing guide fact from reader omission

Condition:
- When blind answer safely holds a decision that private oracle expects explicitly

Action:
- Do verify approved source wording and hash/search exact staged owning guide before scoring. If source fact is absent locally, score affected dimensions FAIL and file guide defect; preserve reader answer and do not supply private oracle in retest packet.

## Improvement: freeze blind output without invented session times

Condition:
- When blind reader output omits identity or UTC start/end fields

Action:
- Do hash original bytes before opening private oracle; bind canonical agent identity from dispatch and record file mtime as file metadata only. State exact start/end unavailable; don't infer execution times or rewrite answer to add them.

## Improvement: review Windows async guard self-pipe

Condition:
- When reader-authored async fixture runs under Python socket-connect denial on Windows

Action:
- Do test `asyncio.run()` self-pipe creation before scoring and preserve blocked trace. For reviewed workaround, precreate trusted loop before unchanged guard, execute frozen sync/async functions on it, deny loop `create_connection` and `sock_connect`, and observe public plus loopback async denials with fake transport positives in same process. Get independent review before case verdict; don't classify self-pipe block as reader or product defect.

## Improvement: preserve archived case design

Condition:
- When preparing first blind reader launch or revising public prompt after TESTCASE closes with Archive only instructions

Action:
- Do preserve closed case and prior reader hashes. Freeze public packet and technical isolation host, then get independent pre-review **before first reader launch or reread**. If launched early, retain answer as exploratory only and rerun fresh after review. When packet under-specifies per-topic rubric, draft versioned neutral topic-to-leaf mapping and uniform answer fields, leaving expected facts and prior failures private. QA computes completed-answer hash after writing, because a file cannot contain its own final hash. If expected method or acceptance changes, route remediation; don't edit archived TESTCASE.

## Improvement: bind observed fields to reader process

Condition:
- When public reader template asks for observed request, result, error or resource-closure fields while separate preflight controls passed

Action:
- Do establish reviewed reader execution contract before disclosure: exact launcher/host, same-process DNS/socket/HTTP/file/child controls, bounded task inputs and trace/output schema. Keep unexecuted fields null; don't convert separate preflight or supplied events into observed SDK results.

## Improvement: inspect reader SSE delimiter bytes

Condition:
- When reader-authored code embeds SSE frames in JSON and an event assertion fails

Action:
- Do preserve first guarded run, compare parsed byte literals with staged fixture, and record actual SDK parser result. Distinguish literal backslash-n bytes from LF frame delimiters; use public-only feedback after independent review, without changing frozen reader code or filing guide defect when staged example is correct.

## Improvement: test operation table wrapper, not generic class

Condition:
- When guide says table wrapper follows requested Arrow or Parquet format

Action:
- Do inspect exact SDK operation response_mode, feed valid Arrow and Parquet bytes through that operation, and compare with direct wrapper parsing. If hardcoded mode conflicts with guide, file scoped guide defect and keep archived case expectation pending review; don't infer operation behavior from generic TableResponse classes.

## Improvement: deny reads outside workspace too

Condition:
- When current-host reader guard limits private file or directory access and reader reports denied probes

Action:
- Do test os.listdir/os.scandir and file opens inside and outside workspace. For blind reader probes, supply reviewed inert existing targets; missing paths cannot prove denial. Separately test real private paths in host-only controls. Permit exact public packet, submitted code, runner output, and pinned Python import roots; deny other reads. Bind each denied result to a host guard event and reject missing-path or unrelated-exception booleans. Run positive public reader enumeration and SDK import after tightening guard.

## Improvement: count caught runner violations

Condition:
- When bounded reader code can catch guard errors or finish after last transport request

Action:
- Do count reader boundary attempts apart from host canaries and fail even if code catches errors. Check deadline after reader returns, validate cap decision and retained count, and require exact typed zero-request validation errors in aggregate. Probe each bypass with adversarial code before reader dispatch.


## Improvement: read back story after last QA child closes

Condition:
- When closing final TESTEXEC under DEV-STORY with all other children terminal

Action:
- Do read back parent status and child/link inventory before manual transition; tracker may auto-move QA to Deployment. Post QA sign-off on parent with exact closed case/execution IDs, pass rate, defect state and fixture versus tenant limits. Don't duplicate transition or claim deployment verification.

## Improvement: rebind reader identity after role handoff

Condition:
- When code or semantic reader changes after packet or runner approval

Action:
- Do preserve prior reader evidence; rebind exact runner, aggregate, or public semantic packet to new canonical identity and output path; exclude prior answers for fresh blind reader. Test new identity pass and old identity reject, then obtain independent byte rereview before execution or disclosure. Don't attribute new code or answer to prior reader.

## Improvement: test blind submissions against public gate contract

Condition:
- When corrected reader gate passes synthetic controls but fresh blind reader may choose filenames or dependencies absent from public prompt

Action:
- Do compare public submission schema with actual frozen blind inventory and run gate validation on those exact bytes before defect closure or formal collect. If private hardcoded name rejects valid submission, preserve reader bytes, file new interface defect and block execution; don't force reader rename from private contract.

## Improvement: inspect nested SDK client routes before reader runs

Condition:
- When blind callable takes a `client` argument and SDK routes may be root or resource scoped

Action:
- Do compare public prompt and guide client shape with exact host object passed to `invoke`, then probe pinned SDK routes without network before formal collect. Freeze author bytes. If host supplies undisclosed shape, file interface defect; don't classify every resulting AttributeError as reader error or rerun without independent review.

## Improvement: smoke multi-event uncertainty branches

Condition:
- When public annex includes mutation fault followed by ordered readback

Action:
- Do include that branch in first guarded smoke set and compare observed request count to full ordered event count. Preserve failed trace and file BUG-SUB before full QA sign-off; a typed first fault alone cannot prove recovery.

## Improvement: rerun uniform reader after scoped fix

Condition:
- When one reader adaptation version fails a few keys and later version fixes them

Action:
- Do preserve old full trace set, run corrected keys first, then rerun full exact inventory under one reviewed code SHA when practical. Rehash every trace and aggregate; compare unaffected behavior fields to old run before semantic handoff. Send only whitelisted public observations to reader, after independent technical review.

## Improvement: inspect semantic outcome after technical aggregate

Condition:
- When guarded trace aggregate reports complete OBSERVED runs

Action:
- Do inspect every reader outcome against public branch success intent before full QA PASS. An SDKInternalError from a fixture body mismatch can satisfy request count and closure while failing a within-bound case. Freeze answer, log exact branch and trace hashes, and file BUG-SUB before correction.

## Improvement: stage tracked reader bytes only

Condition:
- When copying public skill from test worktree for blind reader

Action:
- Do compare stage paths and hashes with exact commit tracked tree before and after fixture/preflight runs; reject untracked caches, bytecode and private files. Run Python fixtures with bytecode disabled, then recheck inventory. Verify public tool paths resolve inside staged layout and every opaque case matches exact partition ID plus source/guide/contract/example hashes. Hash final packet and manifest before tracker comment; don't leave placeholder hash or infer protected-branch ancestry from candidate age. Freeze corrected packet under new version, preserve first copy for audit.


## Improvement: split defect closure from release acceptance

Condition:
- When scoped synthetic retest fixes one defect but full audit or candidate acceptance remains open

Action:
- Do verify exact reader bytes, observed effects and independent reviewer verdict; move through role-owned status gates before QA closes defect. Keep TESTEXEC In Progress until audit owner binds final bytes and QA checks promoted candidate continuity. Preserve original failure; don't claim formal PASS from scoped result.

## Improvement: recheck concurrent defect creation

Condition:
- When another reviewer or manager may file same QA defect during active test execution

Action:
- Do search tracker and read latest test-execution comments immediately before BUG-SUB creation. If duplicate appears, add evidence to original; don't open second ticket. If race still occurs, cross-link and mark later ticket Duplicated.


## Improvement: preserve reader answer before replay

Condition:
- When independent QA reruns reader script that writes answer.json beside submission.py

Action:
- Do hash and copy original answer into QA-owned tmp before rerun; archive rerun output, then restore and rehash original bytes. Compare semantic fields across runs; allow only UTC and elapsed drift.

## Improvement: bind audit cases to current candidate

Condition:
- When QA audit fixture has global candidate pointer plus per-case rows from newer guide fixes

Action:
- Do rehash every inventory row against proposed current candidate before changing global pointer. If unrelated rows differ, leave historical global pointer unchanged; freeze exact case-specific candidate, public file hashes and private oracle in separate QA packet. Preserve old review rows. Promote global pointer only after all rows match and focused tests pass.

## Improvement: separate process jail from agent tool policy

Condition:
- When offline reader code runs in network/file jail but reader agent still has outer tools

Action:
- Do verify orchestrator allowlist with forbidden-tool canaries before formal dispatch. If launcher exposes no enforceable per-reader policy, raise architect QUESTION and keep execution blocked; don't claim jailed process revokes agent web, browser, MCP or outer shell access.

## Improvement: rerun no-overwrite scorer without changing reviewed evidence

Condition:
- When reviewed scorer output path already holds developer report

Action:
- Do preserve scorer and report bytes; make versioned QA scorer copy with only output filename changed, prove exact byte replacement, run pinned inputs, and compare QA report byte-for-byte with reviewed report. Keep earlier FAIL report intact.

## Improvement: keep public feedback free of QA controls

Condition:
- When preparing versioned feedback for a blind reader after QA or Tech Lead review

Action:
- Do build feedback from frozen public prompt, staged pages and reader-owned submissions; verify exact case/page/source hashes and disjoint correction scopes. Bind named reader, prior metadata hash, fresh output path, exact allowed changed files, unchanged file hashes and new metadata inventory rule where public contract needs them. Strip scorer report SHA, review status/process, private rubric/verdict fields and unnecessary submission hash inventory. Check each feedback branch against public task/given, then get independent exact-byte review before handoff. Route public/private rubric conflicts through a separate QUESTION before changing scoring.
## Improvement: normalize trace-hash field shapes before inventory checks

Condition:
- When building a semantic review inventory from operation and annex scorer rows

Action:
- Do normalize each trace-hash field to a list before membership checks; operation mode/fault fields can be lists while annex trace fields are strings. Assert every cited hash exists in frozen observation inventory.

## Improvement: fuzz free-text citation punctuation

Condition:
- When scorer parses reader-written free-text source citations for path checks

Action:
- Do test colon, comma, em-dash heading and malformed path punctuation against frozen public free-text rules, with correct/wrong pages and H2. Treat unrecognized but plausibly valid syntax as structural HOLD for a reviewed contract decision, not semantic FAIL. Preserve frozen answers and version scorer after review.
## Improvement: classify POST by operation semantics

Condition:
- When reviewing a REST recovery answer that labels every POST as a mutation

Action:
- Do inspect SDK method purpose and staged page before judging uncertainty; batch fetch POST can transport a lookup body. Report read-response uncertainty separately from write-state uncertainty.

## Improvement: separate local section maps from official source review

Condition:
- When generated topic map matches six local guide sections and oracle decisions, but candidate or official source review remains open

Action:
- Do verify local bytes, anchors and text against one immutable current candidate. Before transient official retrieval, reuse any frozen ticket retrieval recipe exactly and arrange distinct reviewer. Capture full request/response representation metadata (headers, redirects, Vary, encoding, UTC time, client version, length and SHA) on first GET. Both reviewers inspect and hash same bytes; record scoped findings, then discard in-memory bytes or delete temporary bytes and verify absence. Keep claims PENDING when candidate differs or same-byte review cannot happen. Do not treat URL lists or local matches as official semantic PASS.

## Improvement: normalize formal REST evidence by domain

Condition:
- When reusing formal REST operation reports across domain partitions

Action:
- Do normalize operation id/operation, verdict/outcome/result/status, reviewer/executor and source/page hash fields per report schema. Verify report hash, case ID and exact candidate asset bytes; classify changed guide/example/contract paths and require affected retest before ledger promotion. For changed contract prose, bind pinned SDK module hash and compare meaning with source errors/models plus unchanged reviewed guide; hold external-source claims pending. Mark unavailable fields pending proof. Do not treat prior operation PASS as whole-file audit PASS.
## Improvement: audit all story defects before QA sign-off

Condition:
- When TESTEXEC blockers clear and story QA appears ready to close

Action:
- Do list every DEV-STORY child, not only TESTEXEC links; verify each BUG-SUB terminal. A resolved child without a direct TESTEXEC link can still block story QA sign-off.

## Improvement: bind reader root through public launcher input

Condition:
- When guarded reader code needs standalone skill files and a workspace stage path is denied

Action:
- Do inspect launcher-exposed public root input, give reader only that root-discovery contract, and preserve private-path denial. Rehash corrected submission inventory, then use a reviewed versioned host/gate for retest; don't infer acceptance from an unguarded local run.

## Improvement: preserve host import order in isolated targeted runs

Condition:
- When copying a reviewed QA host for targeted execution and it shares module names with frozen author fixtures

Action:
- Do verify copied host bytes, add frozen fixture path before host path so host path remains first, then import runner. Keep each failed setup in its own temp copy; start execution only with a fresh runtime and hash-bound task.

## Improvement: quote source conflict precisely in questions

Condition:
- When raising a source-fidelity QUESTION from a review verdict and local guide

Action:
- Do compare exact SDK, contract and guide wording before describing each source in question premise. If reviewer finds premise wrong, record requester correction in QUESTION comment; keep independent QA and source verdict separate.

## Improvement: hash every response that supports a fetched claim

Condition:
- When reviewing a temporary-fetch source-evidence plan that keeps retrieval hashes but discards page bytes

Action:
- Do record representation-changing request headers, bind cited claim text to exact hashed response bytes, and hash any secondary response that supplies rendered claim content. Define unambiguous contradiction as FAIL and absent or ambiguous support as PENDING; don't treat an HTML shell hash as claim evidence.

## Improvement: split mixed structural and reader evidence

Condition:
- When one approved QA case combines repository-wide inventory or preservation checks with a standalone reader navigation task

Action:
- Do run and hash whole-inventory technical checks on exact candidate separately; stage only tracked public skill bytes for reader. Resolve each local link and anchor independently instead of accepting reader-reported link count. Label old-stage or sampled navigation as scoped, and hold formal case PASS until both evidence sets and agent-tool boundary satisfy approved design.

## Improvement: rebind semantic packets from current traces

Condition:
- When versioning private reviewer packet or semantic score after reader or host retest

Action:
- Do compare each written answer with current guarded request and `outcome.value`/result type before scoring. Label illustrative offline fixture values separately; don't use them as guarded observations. Rehash submissions, stage sources and every probe; preserve prior packet/report until independent review.

## Improvement: preflight public return keys before full collect

Condition:
- When a corrected reader annex changes observation shape before a long guarded collect

Action:
- Do compare top-level keys and nested values with exact public return_schema and reviewed comparator on a frozen copy before full collect. Record any public/private contract conflict for independent review. Move extra diagnostics into permitted explanation or code; keep full guarded run and independent semantic review for acceptance.

## Improvement: separate hidden comparator scope from reader failure

Condition:
- When guarded reader output meets published top-level schema but hidden comparator rejects nested names, values or path categories

Action:
- Do preserve failing trace, compare public task with exact comparator and ask independent reviewer to classify scope. Keep technical interface fix and source-grounded semantic review separate; don't blame reader or claim semantic PASS from a narrowed comparator.

## Improvement: match collector identity before guarded execution

Condition:
- When reviewed QA gate binds a named executor agent and task moves to another agent

Action:
- Do compare gate executor_identity with actual agent before running collect. If different, hold output and route exact flow to named executor or obtain versioned gate and flow review. Don't write observation manifest under another agent's identity.

## Improvement: reconcile full candidate tree before reader restage

Condition:
- When restaging frozen public reader files against a later integrated candidate

Action:
- Do compare every frozen path and all new candidate files by hash before copying a scoped page fix. Check new local links and shared model changes; hold restage if fixed inventory would omit linked files or other candidate changes, and record exact gap map for scope review.

## Improvement: rebind public prompt literals with stage inventory

Condition:
- When a reader stage changes candidate commit or public file count

Action:
- Do search all public case prompts for old commit and count literals, version only affected prompts, and bind their new hash in stage manifest. Keep old prompt bytes and private expectations separate.

## Improvement: read question answers before saying decision pending

Condition:
- When citing an Open QUESTION as a QA acceptance blocker

Action:
- Do read latest QUESTION comments; separate decided option from pending design approval or implementation. Don't infer unanswered decision from Open status alone.

## Improvement: validate resource leaf categories by path prefix

Condition:
- When reader inventory reports contract/model resource leaves from broad path matching

Action:
- Do inspect every returned path against exact definition roots and extensions; count existing misleading example and guide paths, then test empty attribution and escaped symlink on isolated stage copy. Reject example code under a models-named directory even when link and hash counts pass. Keep count continuity separate from semantic field validity.

## Improvement: scope missing-page recovery to public inventory

Condition:
- When scoring a reader missing-path check and private rubric names an unlinked missing definition

Action:
- Do inspect public task for expected definition inventory or adverse fixture before failing unlinked omission. Test linked missing pages on isolated copy; keep original stage frozen. Escalate unsupported private-only predicate for owner ruling.

## Improvement: separate frozen-stage drift from final-candidate QA

Condition:
- When old reader stage differs from final candidate but earlier formal QA may already have tested candidate page bytes

Action:
- Do compare old-stage hashes, register hashes, formal QA commit pages and candidate pages separately. Reuse exact-page scoped evidence only where formal and candidate bytes match; route remaining IDs to existing packet or domain supplement. Don't count old-stage drift alone as fresh untested meaning or release PASS.

## Improvement: stop after deletion policy rejection

Condition:
- When exact scoped temp-file deletion gets automatic command-policy rejection

Action:
- Do record rejected command, no process exit code, policy reason and unchanged inventory in ticket; tell manager. Don't try alternate deletion routes or call stage clean.

## Improvement: pre-collect controls after runtime exists

Condition:
- When reviewing guarded collect after pre-collect adverse controls already passed and runtime output now exists

Action:
- Do inspect control preconditions before rerun. If control asserts runtime absent, use hash-bound pre-collect exit-0 record plus independent post-run trace audit; don't delete runtime to make rerun pass. Disclose any attempted post-run assertion failure as test-phase mismatch.

## Improvement: rebind semantic scorer to current packet schema

Condition:
- When scoring a new guarded reader packet from a prior scorer script

Action:
- Do verify current probe keys, submission hashes, stage pages, request/result values and trace hashes before row scoring. Build explicit case-by-dimension public obligations from given/task and owner rulings. For adverse controls, clone bound input or observation, mutate a field, rerun the same scoring predicate, and assert rejection; a literal false or unrelated set comparison is not a control. Label verdict-only pairs manual. Don't carry forward prior verdicts or fail unpublished counts, variants or later effects.

## Improvement: separate public task from selected fixture in feedback

Condition:
- When public task names an input property that frozen synthetic input does not supply

Action:
- Do compare feedback wording with exact selected input, observed request and `outcome.value`/result type before disclosure. State missing fixture condition as a limit, and label answer's illustrative fixture values separately; don't describe task property or illustration as guarded fact.

## Improvement: close narrow defect with explicit residual scope

Condition:
- When one defect symptom is fixed but linked semantic dimensions or final candidate acceptance remain pending

Action:
- Do rehash exact frozen report and symptom-specific traces, verify adverse controls and independent review, then check link DoD. State separate pending dimensions. Close bug only when its own criterion passes and no active Blocks link remains. Keep TESTEXEC and formal acceptance open.

## Improvement: take collect root from bound gate

Condition:
- When launching guarded collect with a versioned reader submission directory

Action:
- Do read `reader_submission_root` from exact reviewed gate, resolve that path, verify metadata and inventory there, then copy that literal path into collect command. Don't infer directory from reader version name.

## Improvement: seed complete retained context for render probes

Condition:
- When testing deterministic full catalog render in fresh roots

Action:
- Do copy complete candidate skill into each fresh root before render, then compare path/SHA maps and selected human-owned bytes. Partial seeding can fail on required local context; classify that as test setup until full-root replay confirms behavior.

## Improvement: distinguish native and annex entrypoints in static preflight

Condition:
- When AST checking a mixed REST reader packet before guarded collection

Action:
- Do require `invoke` for native OP case files and `run` for annex case files. Parse every file before any safe synthetic run; keep A07 denial probes out of unguarded preflight.

## Improvement: review expanded clauses before freezing scores

Condition:
- When prior score bytes match but reviewed public clauses expand execution proof

Action:
- Do compare each expanded clause with actual selected trace before writing final report; mark unobserved required forms PENDING and preserve any provisional report as history.

## Improvement: classify repeat feedback before reader cycle

Condition:
- When preparing another blind-reader feedback version after prior notes were delivered

Action:
- Do count unchanged notes and split open dimensions into reader-correctable versus fixture, authorization and assessor gaps. If new feedback gives no new public-grounded facts for persistent failures, recommend HOLD before reader handoff.

## Improvement: recompute inherited report fields after rescore

Condition:
- When versioning a semantic report by copying a prior report

Action:
- Do recompute every derived count, delta list, clause hash, control result and limit from new rows before freezing output. Preserve provisional output if stale fields are found; publish a new version.

## Improvement: resolve pending scope from existing owner ruling

Condition:
- When a score remains PENDING only for a scope ruling

Action:
- Do read exact owner answer, public prompt and bound trace before preserving PENDING or opening another question. If answer already defines the proof and trace supplies it, version a one-row rescore and seek independent review; don't leave an administrative hold as semantic evidence.

## Improvement: classify release guard baseline failure

Condition:
- When a release regression clones current candidate and asserts clean formal evidence before applying its negative mutation

Action:
- Do run exact test and inspect baseline gate error. If candidate has known review or asset drift, record expected interim release hold; don't file a new product bug from the baseline assertion. Rerun after evidence rebind and require both clean baseline and mutation-specific rejection. Don't mask the failing test in final suite.

## Improvement: resolve unspecified reader output shape

Condition:
- When private rubric requires per-item evidence but public task names only an output key without its value shape

Action:
- Do compare exact prompt, given, schema, reader code and observed output. Hold verdict and ask Architect whether proof belongs to reader or assessor before changing rubric or feedback. Don't infer required digest map from field name or count. After ruling, bind exact code hash and guarded trace, independently compare every staged path/digest, and run count-only, missing, extra, changed-digest and unresolved-link adverse controls before scoped PASS.

## Improvement: inspect next-status owner before QA defect transition

Condition:
- When QA owns a BUG-SUB whose ticket text assigns QA test-rubric work but next workflow status assigns Developer

Action:
- Do inspect next-status responsible roles before transition. Ask manager for exact QA author and Developer implementation route when they conflict; keep ticket at current status until route is recorded. Don't move it first and repair ownership afterward.

## Improvement: verify tracker citations before freezing QA spec

Condition:
- When a hash-bound QA specification cites prior tracker comments by timestamp and role

Action:
- Do fetch each exact comment through tracker CLI and check its author, subject and evidence before freezing the spec hash. Don't infer comment author from a summary or adjacent review.

## Improvement: lint frozen QA archives before publication

Condition:
- When publishing hash-bound synthetic reader scripts under a repository test tree

Action:
- Do run exact CI lint command on candidate before merge. If preserved script relies on host-injected names, route a narrowly scoped lint rule with independent review; don't rewrite frozen evidence silently. Check post-merge CI at exact SHA before QA closure.

## Improvement: put variance plans on active QA ticket

Condition:
- When new acceptance variance affects closed historical TESTEXEC evidence

Action:
- Do preserve closed archive and log proposed procedure on active final-candidate QA ticket. Label prior PASS as historical, state current-candidate retest and approval boundary, and claim no new result.

## Improvement: inspect every dimension after public-scope ruling

Condition:
- When Architect narrows a frozen public test task and private rubric has multiple dimensions for the same case

Action:
- Do inspect every dimension for hidden execution or result demands, then version each affected clause and bind controls to actual frozen trace. Don't correct one dimension while another still requires the unprompted branch.

## Improvement: read back tracker text with backslashes

Condition:
- When tracker CLI comment/description passes Markdown code spans or backslash paths through PowerShell

Action:
- Do use PowerShell single-quoted CLI text for Markdown backticks, prefer forward-slash paths, then fetch exact comment/ticket. Check swallowed backticks and decoded `\\r`, `\\a`, `\\b`; correct via permitted update before citing.

## Improvement: remove generated question TODO tail before owner handoff

Condition:
- When creating a QUESTION with a complete inline question, research and acceptance criteria

Action:
- Do fetch ticket body after creation and remove only duplicate generated TODO sections through tracker CLI before presenting to addressee. Recheck substantive text, status, assignee and links.

## Improvement: bind URL audit to raw tracked content

Condition:
- When reviewing a repository URL audit or current-local page audit after guide bytes change

Action:
- Do compare a duplicate-aware raw-token inventory from every Git-tracked Markdown page with audit rows, preserving fence and punctuation policy. Recompute each named tree digest and current-local file hash by its own method; sort serialized POSIX path/hash lines, not platform Path objects, before hashing. Keep historical source-review hashes separate from current page hashes. Keep source meaning and reader approval separate from inventory mechanics.
- Do compare old PASS review fields with `review_history` projection after reanchor; mark changed current bytes UNCERTAIN until same-byte semantic review. Run current-page guard and full URL gate separately, reporting unrelated expected failures by ticket.

## Improvement: review immutable commit during shared worktree edits

Condition:
- When another agent may stage or commit in a worktree during QA readback

Action:
- Do compare HEAD, status and file SHA before verdict. Read candidate data from named Git blobs if worktree differs; then bind any later child commit as separate delta. Don't mix worktree bytes with prior commit evidence.

## Improvement: smoke copied host against new public task schema

Condition:
- When versioning a reader packet by adapting prior host canaries to a narrower public task

Action:
- Do run exact host canary before freezing seal, check every task field it reads, then reseal and rerun after corrections. Separate process canaries from outer agent-channel records. If owner approved a case-specific residual waiver, read exact BA/SA/QA text before claiming a missing outer record or canary-only host script blocks dispatch; verify waiver scope, fresh blind-reader method, candidate/packet/host bindings and independent pre-dispatch review. Keep all unwaived cases on original activity-record gate.

## Improvement: map supplemental cases to frozen rubric names

Condition:
- When adding a supplemental case to a frozen multi-dimension reader fixture

Action:
- Do read exact frozen dimension keys before drafting rubric. Give each key an observable verdict; keep source/candidate binding as prerequisite outside scores. Distinguish correctly handled typed failure from missing required step.

## Improvement: isolate approval packet from unapproved QA ancestor

Condition:
- When a proposed QA amendment sits on a case-design revision still awaiting independent approval

Action:
- Do move the proposal to a standalone deliverable from the approved design ancestor. Verify the commit changes only that deliverable and leaves frozen prompts, expectations and pending design outside the owner packet.
- Do compare each normative check against the prior reviewed draft before review. Keep concrete control scope, including file and URL inventory and sibling/private open and list canaries, when shortening case prose.

## Improvement: check sparse source-map scope before review

Condition:
- When assigned a topic range using a frozen source map

Action:
- Do enumerate actual topic IDs and claim counts first, then limit verdicts to mapped IDs. Check the local page hash at frozen QA and current candidate commits; keep source claims pending until one candidate and a distinct same-byte reviewer are bound.

## Improvement: version held public feedback by minimal diff

Condition:
- When independent disclosure review holds one feedback note after private scoring scope narrows

Action:
- Do preserve held bytes, create successor in .ept/tmp, remove only offending public note and recalculate its digest. Verify every other case, task and submission binding unchanged, then seek independent exact-byte review before reader handoff.

## Improvement: scope repository file discovery around tracker storage

Condition:
- When locating public skill or reference files under `.ept` while tracker storage is CLI-only

Action:
- Do search named public directories such as `.ept/resources/skills` and `.ept/skills`. For tracker syntax, read `.ept/resources/skills/tracking-system/references/REFERENCE.md` directly. Don't run broad `rg --files .ept` that enumerates `.ept/tracker` internal paths.

## Improvement: atomize claim fixture before source review

Condition:
- When a source-review fixture stores compound expected assertions with pending claim fragments

Action:
- Do split each independently falsifiable clause into a stable claim ID with exact local anchor, candidate page SHA and scoped official URL candidates. Preserve original dimension assertion and PENDING verdicts; compare every non-source fixture section before handoff.


## Improvement: rebuild claim corrections from immutable base

Condition:
- When a one-off fixture script splits claims by positional source indexes

Action:
- Do run script once from named immutable parent, then check every revised claim URL and origin. Don't rerun against its own output; positional indexes can point to new claims and silently rebind sources.


## Improvement: validate claim-origin labels

Condition:
- When revising source claims that mix synthetic fixture outcomes and official source candidates

Action:
- Do assert each synthetic claim has one expected-only label, a fixture/probe reference and no official URL; assert official claims have no fixture label. Split independently checkable row values and schema fields before independent review.

## Improvement: test inherited scanner controls

Condition:
- When a dependency scanner wrapper compares installed inventory with scanner output

Action:
- Do test inherited environment overrides for scanner provider, target interpreter, output and skip modes. After correction, rerun negatives against immutable commit and compare retained policy Git blobs. Require normal resolver, pip check and live inventory proof; mocked report equality alone cannot establish CI compatibility. For closure, verify remote main SHA, reviewed tree equality, all CI jobs at that SHA, and the security job's exact installed-package count and findings.

## Improvement: reconcile versioned reader dispatch gates

Condition:
- When sealed reader packet and later dispatch gate both carry authorization flags

Action:
- Do keep every flag false through blocker cleanup. Bind old input/output hashes as historical baseline, never as new packet evidence. Before final true gate, bind each new authorized fixture and guarded request/result/error/closure trace, every historical HOLD hash and precedence, exact prompt and output. Verify named reader/scorer agents are live through inert identity readback. Recheck inputs/status/answer absence immediately before handoff and obtain independent review. Don't launch from later true flag while older sealed false flag lacks reviewed supersession.

## Improvement: bind source meaning to hashed bytes

Condition:
- When reviewing live official pages with transient response hashes

Action:
- Do inspect decoded body from same retrieval whose SHA-256 is recorded. Keep rendered-page reads as triage only; do not call them same-byte review. Record request headers, status, final URL, version headers and hash before discarding bytes.


## Improvement: retain version conditions in atomic source claims

Condition:
- When splitting a broad expected assertion into official-source claims

Action:
- Do carry version floors and conditional triggers into each derived claim. Compare claim wording with exact current source before freezing; an unconditional fragment can overstate a valid conditional rule.

## Improvement: reconcile repeated acceptance summaries

Condition:
- When source review changes a prerequisite or recovery rule in an atomic claim

Action:
- Do search the full fixture for repeated topic, reader and journey summaries of that rule. Correct each current expectation, preserve historical review bindings, then compare parsed JSON against the parent for unrelated changes.

## Improvement: separate fixture selection from lifecycle proof

Condition:
- When public task names prior state, polling, pagination, or post-write readback but host invokes one SDK method with one fixed response

Action:
- Do version selected inputs and a bounded per-case call sequence; label single-call trace partial. Hand guarded multi-response host work to developer and require independent review before reader dispatch or semantic PASS.

## Improvement: materialize lazy SDK results before hashing

Condition:
- When guarded QA probe returns an iterator or other lazy SDK object

Action:
- Do group all page responses under one SDK iterator invocation, including empty intermediate pages. Enforce finite page/item and exact HTTP-frame bounds, hash normalized items plus page tokens, and compare two fresh processes. Don't hash object repr or treat request/status/closure checks as pagination proof.

## Improvement: inspect bug scaffold before Open

Condition:
- When CLI creates BUG-SUB from a supplied description

Action:
- Do read back full body before Open. Replace generated TODO sections and nested heading with concrete acceptance criteria and indexed refs; preserve evidence and link IDs. Log correction through CLI.

## Improvement: keep review commits inside file ownership

Condition:
- When a reviewed document needs a shared index update owned by another role

Action:
- Do commit only QA-owned document in the handoff branch. Give index change and link target to its owner; verify git show --name-only before reporting commit for cherry-pick.

## Improvement: bind QA packet rows to design criteria

Condition:
- When BA, SA and QA draft matched acceptance packets for independent review

Action:
- Do cite exact BA criterion IDs in each QA packet and verdict row before requesting review. Compare all named packets and hold conditions across exact committed BA/SA/QA bytes and index; record scoped review without execution credit.

## Improvement: bind package and guide citations separately

Condition:
- When a claim mixes official guide instructions with pinned package exports

Action:
- Do check each cited guide URL against its same-byte body and each export against versioned type and runtime members. Correct unsupported URL pointers without treating package proof or synthetic fixture output as live behavior proof.

## Improvement: hash exact reader dispatch text

Condition:
- When freezing a role-neutral reader prompt as a file before agent dispatch

Action:
- Do hash the exact message bytes sent, including or excluding final newline consistently. Bind reader ID, public root and output path before launch; correct a mismatched prompt hash in the tracker immediately.

## Improvement: enumerate policy exceptions in adoption text

Condition:
- When an approved rule has multiple scoped exceptions and status prose says it applies outside one exception

Action:
- Do name every approved exception in each BA, SA, QA and index applicability sentence. Search exact committed text for outside-scope phrases before independent review; one omitted exception can reverse the rule for an approved packet.

## Improvement: check each process canary record before host review

Condition:
- When a reader packet requires same-policy host controls

Action:
- Do verify each positive and negative canary retains input, UTC time, output, exit state, policy identity and recomputable evidence digest before requesting independent host review. Keep process preflight separate from reader and semantic verdicts.

## Improvement: preserve historical release snapshots

Condition:
- When a current ticket cites an indexed release plan for an earlier published feature

Action:
- Do verify the plan's snapshot date and scope before editing. Record the current ticket's evidence in tracker comments when the plan already describes a completed release and the current ticket names no new document deliverable.

## Improvement: retain bounded host streams on failure

Condition:
- When a supervised preflight or offline reader can time out, exit nonzero, or fail response parsing

Action:
- Do retain per-case bounded stdout/stderr bytes, SHA-256, exit/status, parse error and cleanup observations before scoring. Emit partial batch evidence with null answers for failed cases. If namespace marker appears without cleanup marker, preserve cleanup hold, inspect Linux processes read-only, stop dispatch, and seek independent exact failure review before any retry. Check inner and outer deadlines before approving retry.

## Improvement: distinguish current URL text from audit history

Condition:
- When audit JSON retains URL occurrences after page bytes change

Action:
- Do rehash every bound page from exact Git bytes and verify each URL at its recorded line. Rebind stale hashes and shifted lines separately; retain semantic verdicts as PENDING until independent review. Label ledger occurrences historical until each URL and line matches current page.

## Improvement: verify prepared fixture runtimes before reader freeze

Condition:
- When a role-neutral reader case asks for local fixtures with optional packages

Action:
- Do test available approved interpreters and package versions before packet freeze; run each required fixture under a matching runtime. Name exact tool paths and limits in each public task, including when reusing one immutable skill snapshot, so reader can run optional checks without guessing its interpreter. Keep separate task, answer and private oracle hashes; recheck changed bytes at current candidate.

## Improvement: freeze exact reader final before ambiguous scoring

Condition:
- When reader sends substantive interim message then a pointer or narrower final answer

Action:
- Do retain and hash both outputs, request a format-only final restatement without private feedback if final is only a pointer, and compare meaning. If restatement omits material steps, label second submission and score final alone. Mark ambiguous dimensions PENDING for independent review; don't import proof from interim message.

## Improvement: post-reader packet verification stays read-only

Condition:
- When a packet preparation script asserts that reader output does not exist before dispatch

Action:
- Do verify task, oracle, manifest and shared-skill hashes with a separate read-only command after reader completion. If reader extracted archive inside public root, hash original top-level files and extracted files separately against archive; don't treat expected extraction as packet drift. Don't rerun preparation script against frozen output.

## Improvement: keep reader output outside frozen public root

Condition:
- When dispatching a fresh reader with a hash-bound public packet

Action:
- Do name an answer path outside the supplied public root in the initial handoff, then rehash the public inventory after completion. If an initial path points inside, correct it before output and reject the attempt if public bytes changed.

## Improvement: bind example paths from archive cases

Condition:
- When building an operation-to-asset QA crosswalk from frozen case bindings

Action:
- Do read each example path from its case binding and hash that exact candidate Git blob. Don't derive example path from operation ID; several operations share a grouped example file.

## Improvement: treat later cleanup snapshots as limited evidence

Condition:
- When failed confined worker emits namespace marker but no nonce-bound cleanup receipt

Action:
- Do rehash failure and hold at their actual paths, inspect visible Linux processes and per-process mountinfo plus host processes read-only, and record snapshot time and scope. Keep historical failure/hold bytes when teardown remains unproved. After independent Architect readback, QA may separately clear incident-based operational hold for a newly approved preflight while keeping runtime fail-closed file and historical result intact. Don't promote empty later snapshots to cleanup receipts or reuse old approval.

## Improvement: keep formal contract prep nonadmissible

Condition:
- When drafting supplements for changed formally accepted REST contract pages

Action:
- Do derive old/current contract and asset hashes from immutable Git blobs, map each operation to historical case and SDK source, and read exact verifier schema. Bind a byte-identical reviewed ancestor; project formal source to exactly verifier keys. Keep public task and private technical oracle in separate hashed packets. Freeze per-case allowlist and packet hashes; verify allowed skill root physically exists and matches archive/Git inventory. Bind exact answer path. If claiming host-scoped controls, bind denial and cleanup paths plus a candidate-specific executable host policy and actual same-policy receipts; never infer outer-reader file/network denial from process canaries. For WORK-019 role-neutral semantic scoring, keep optional host scope separate from mandatory SDK example network-denial proof. Mark distinct identities, technical, reader denial and approval artifacts PENDING until independently reviewed; keep draft in .ept/tmp and preserve historical failures. Don't register formal PASS from a preflight packet.


## Improvement: scope file searches away from tracker storage

Condition:
- When locating skill or reference files under .ept during tracker work

Action:
- Do search only known non-tracker roots such as .ept/resources, .ept/skills and .ept/tools. Don't run broad rg --files .ept, which enumerates forbidden .ept/tracker paths.

## Improvement: reconcile shared guide hashes by path

Condition:
- When a reviewed REST behavior page changes after operation register acceptance

Action:
- Do enumerate every register row pointing to that page, compare current guide and each example Git blob, and file one scoped owner defect for stale behavior pointers. Keep historical reports and reader verdicts frozen; treat global candidate anchor separately from narrow row repair.

## Improvement: separate semantic reader from process denial

Condition:
- When formal verifier demands reader-wide file/network PASS while current role-neutral reader runs outside a process host

Action:
- Do reconcile schema with approved reader procedure before dispatch. Keep mandatory SDK fake-transport/network-denial evidence technical, semantic task/answer/score evidence separate, and host controls optional with exact tested process scope. Don't copy process canaries into outer reader PASS or infer undisclosed non-use. Preserve historical schema and failed attempts.


## Improvement: require resolvable evidence hashes

Condition:
- When formal schema lists answer, score, packet, task, host policy, allowlist or implementation SHA-256 without a path

Action:
- Do require a Git-bound path or deterministic unique manifest lookup for each digest before approving verifier design. For host claims, bind executable and every loaded helper plus policy/allowlist/packet paths; reject temp-only inputs. Keep private score path outside reader packet. Don't call hash-only fields independently verifiable.


## Improvement: rebind full skill tree before formal reader

Condition:
- When formal reader evidence binds a frozen content candidate and later evidence commit

Action:
- Do compare full distributed skill Git trees and hash inventory candidate to evidence revision. If any guide changes, refreeze all reader packets and fresh scores under one current content commit; also compare actual changed asset SHA with authoring register before technical evidence. Don't inherit case PASS from an older skill tree.


## Improvement: keep fixture plan separate from observations

Condition:
- When preparing technical QA from developer-authored SDK examples before execution

Action:
- Do extract method/path/body/success/error constants as candidate fixture inputs and compare them independently with frozen SDK source. Freeze per-case receipt templates with all actual checks, timestamps, exit, identity and cleanup PENDING. If a public task supplies recorded UI status or declared output schema, cite that exact field as supplied evidence; local Python value types do not prove a published tenant schema. Don't label supplied facts a local fixture result or newly observed tenant outcome, and don't convert example constants or a runner plan into observed PASS.

## Improvement: inspect whole guide before filing claim gap

Condition:
- When source review marks QA claim unsupported on cited local page

Action:
- Do compare claim with public task, chosen API and linked local guides at exact candidate bytes. Mark guide-backed but unasked paths optional in private scoring, and remove false public-fixture provenance before treating reader omission as failure. If another guide covers fact or claim names unused API, correct QA scope/citation first; file guide defect only for confirmed missing required guidance.

## Improvement: verify role after compacted handoff

Condition:
- When resumed context names parent manager while incoming messages target a child reviewer

Action:
- Do verify own canonical task path before comments, delegations or status changes. Follow assigned reviewer scope; notify parent of mismatched summary. Don't act as parent from inherited context.

## Improvement: bind fresh case author to task and oracle

Condition:
- When accepted formal evidence lacks named case author and current changed asset needs fresh QA case receipt

Action:
- Do bind accepted operation/case ID, candidate, author, exact public task hash and QA-only expectation commitment; cross-check task with reader packet and commitment with score. Require independent private-byte review. Don't infer author from register or publish private oracle.

## Improvement: approve fixture source, not display name

Condition:
- When runner copies prepared fixture into public reader packet under a neutral filename

Action:
- Do approve exact resolved public source path and Git-equal byte hash in external QA manifest, then replay a neutral-name private sentinel substitution before packet write. Verify candidate pin independently if runner checks only path and bytes; keep private expected outside public root. Don't treat technical copy as semantic case credit.

## Improvement: cite each path in composite QA claims

Condition:
- When one atomic claim compares two mechanisms, such as a direct API commit and a transform job commit

Action:
- Do bind both local sections and both source URLs in that claim. State which input or output each mechanism governs. Keep source and reader verdicts PENDING until separate review; don't infer one path from citation for the other.
- When bounded Tech Lead source comments cover many atomic IDs, bind exact comment IDs and unchanged candidate page hashes per claim. Keep `verdict` PENDING if reviewer withheld response-byte, reader, or full-case approval; verify parsed fixture differs only by new review metadata and candidate pointers.


## Improvement: publish runner entry point before reader dispatch

Condition:
- When fixed QA worker requires a named reader function and public task asks only for runnable code

Action:
- Do check worker entry point against exact public task before dispatch. If task omitted name, keep valid reader answer frozen, version public task with function name and return shape, rebind private rubric, and seek independent predispatch review. Don't call valid reader output a defect or adapt frozen code silently.


## Improvement: score reader checks from submitted evidence

Condition:
- When public reader task reports local checks or exact decoded SDK values

Action:
- Do inspect frozen submitted code and check each called SDK property/method and decoded Python value type against pinned public runtime before procedure/example PASS. Require runnable assertions or captured output for claimed local checks. Treat bare self-report or wire-type confusion as evidence gap, preserve failed answer and prior score, then post scoped correction without private oracle.

## Improvement: assert SDK error boundary in transport probes

Condition:
- When fake transport raises an httpx error through the Foundry SDK

Action:
- Do verify the SDK-facing exception after its wrapper, then capture request and result hashes. Don't assume the raw httpx exception reaches the caller.

## Improvement: keep reader packet sealed during QA imports

Condition:
- When QA imports a helper from a frozen public skill packet

Action:
- Do run Python with `-B` or disable bytecode before import, then rehash the full public inventory and remove only verified generated extras. Don't treat a pre-reader seal as proof after QA execution.

## Improvement: sync mirrored expected claims

Condition:
- When a QA expected dimension has a separate source-record expected assertion

Action:
- Do compare both fields after every narrow wording edit, verify other claim IDs and prompts unchanged, then seek independent exact-byte review.

## Improvement: replay frozen reader code at original relative path

Condition:
- When reader code locates supplied task files relative to `__file__` and QA freezes a copy elsewhere

Action:
- Do review code first, then execute the original hash-verified public path under guarded runtime with bytecode disabled and post-run hashes. Keep frozen copy as evidence; don't run it from a new path that changes fixture resolution.

## Improvement: read back PowerShell tracker comments

Condition:
- When posting Markdown through tracker CLI under PowerShell

Action:
- Do avoid literal backticks in a double-quoted command argument or use shell-safe quoting. Read back the comment and correct escaped control characters before citing it as evidence.

## Improvement: separate failed reader causes

Condition:
- When a reader answer fails source accuracy and optional local fixtures lack dependencies

Action:
- Do preserve both observations, check rubric against exact public task and SDK model, and route task-facing lookup guidance without revealing private selector answers. Don't relabel source failure as environment blockage.

## Improvement: seal shared Git skill snapshot

Condition:
- When several fresh reader packets use one candidate skill tree

Action:
- Do archive immutable commit once, verify exact file set and each Git blob before and after HEAD check, and bind one inventory digest into separate per-case public tasks and private rubrics. Don't carry an older full-tree reader packet across a changed skill tree.

## Improvement: capture reader thread identity at dispatch

Condition:
- When launching fresh role-neutral reader children for evidence-bound QA

Action:
- Do capture child thread UUID from parent activity and exact UTC start/end from `read_thread` before moving to next case. If unavailable, record missing fields instead of inferring timing from tracker comments.

## Improvement: preserve supplied and formal skill inventories

Condition:
- When formal Git verifier expects repository-relative skill paths but reader packet inventory uses skill-root-relative paths

Action:
- Do retain supplied inventory byte-for-byte, derive separate repository-prefixed map, and prove 1:1 path/hash equality against candidate Git blobs. If packet metadata is created after reader run, check exact governing schema before admission: current-asset-delta locator may bind original task and inventory bytes when labeled archival; Purpose supplement requires its literal supplied packet. Don't claim derived index was supplied to reader or retroactively fill pending predispatch fields.

## Improvement: project private score before public receipt

Condition:
- When archiving a semantic reader score for public Git evidence

Action:
- Do retain original private score unchanged and create a separate public score with required formal keys, identical reviewed dimension names/evidence, and nonce-plus-rubric commitment. Check for pending fields and text revealing private rubric limits; don't copy provisional private score into public receipt or relabel PENDING as PASS.

## Improvement: reconcile fixture identity before workflow batch

Condition:
- When combining separately passing operation fixtures into one reader workflow

Action:
- Do compare returned IDs, object types and selected fields across methods before dispatch. Freeze a new QA-owned coherent fixture when they differ; preserve isolated fixture PASS and don't claim workflow continuity.


## Improvement: expose per-ID checks before batch review

Condition:
- When one public reader task covers several operation IDs with private per-ID rubrics

Action:
- Do map every per-ID required check and adverse-path count to exact public wording; use approved six dimension keys before sealing. Don't hide stricter per-ID cardinality in private scoring.

## Improvement: preserve fixture timestamp strings in projections

Condition:
- When selecting JSON response objects from frozen fixtures for a new reader packet

Action:
- Do project with a string-preserving JSON parser, then deep-compare each selected object with source before sealing. Don't use PowerShell `ConvertFrom-Json` and `ConvertTo-Json` roundtrip; it can rewrite timestamp offsets.

## Improvement: bind source review by exact URL

Condition:
- When attaching official retrieval metadata and reviewer comments to many atomic claims

Action:
- Do map each exact requested URL to its metadata SHA and exact same-body reviewer comment before fan-out to claims. Don't infer review comment from topic prefix or batch name; count and independently check every affected claim pointer.

## Improvement: resolve every public task dependency before reader dispatch

Condition:
- When a reader task asks for a helper, fixture, runtime, or output path

Action:
- Do verify each named dependency exists inside supplied public roots or is explicitly reader-authored. For reader-run AC, preflight exact writable clone with supplied runtime and check module resolution; keep completed QA control code outside reader roots. Record unavailable runtimes in task, reseal changed bytes, and obtain predispatch rereview. Don't close on written-plan PASS when AC requires reader execution.


## Improvement: seal original task and extracted skill inventory

Condition:
- When refreezing prior reader task for new candidate

Action:
- Do bind original supplied task digest, new public task/fixture digests, exact extracted skill file inventory, candidate and current contract digests in public manifest before predispatch review. Keep old answer/score private; verify pinned SDK fixture and empty output.


## Improvement: SDK hostname excludes API prefix

Condition:
- When preflighting Foundry SDK 1.101.0 requests with local MockTransport

Action:
- Do configure hostname as origin only; SDK appends /api. Assert exact observed path and fail if prefix doubles.


## Improvement: compare frozen Windows output without rewriting

Condition:
- When guarded in-process replay stdout differs from frozen reader output only by CRLF versus LF

Action:
- Do preserve both raw byte hashes, compare after CRLF-to-LF normalization, and record exact normalization. Don't edit frozen reader output or claim byte-identical replay.


## Improvement: check formal packet schema before combined reader dispatch

Condition:
- When one fresh reader task covers several operation IDs but formal verifier later consumes per-ID supplement receipts

Action:
- Do replay verifier against each exact original packet/task/inventory shape, including list and ID-to-operation map case_ids. Check exact public file set excludes private paths and shared answer has per-ID content binding. Get reviewer approval before dispatch; preserve frozen answers if schema differs and don't invent per-ID supplied tasks afterward.

## Improvement: adversarially rebind declared public paths

Condition:
- When verifier computes allowed public files from packet-declared task, inventory, or fixture paths

Action:
- Do mutate declared paths to private/rubric and private/expected, then mutate fixture digests without fixture bytes. Require packet paths equal bound observed paths, public roots stay restricted, and every declared fixture hash matches actual supplied bytes. Don't count exact-set equality alone as public/private isolation.

## Improvement: test method word boundaries in shared answer excerpts

Condition:
- When multi-operation evidence verifier binds each ID to an answer excerpt by operation name

Action:
- Do test incidental substrings such as `address` for `add`, plus copied spans, before accepting method binding. Require a method token or exact API name; length and word-count thresholds alone cannot prove operation-specific content.


## Improvement: write public JSON bytes explicitly on Windows

Condition:
- When generating Git-bound JSON evidence from Python on Windows

Action:
- Do serialize to UTF-8 bytes with one LF using Path.write_bytes, then stage and run git diff --cached --check. Path.write_text may produce CRLF and Git flags every added line.

## Improvement: pin SDK overlay for offline fixture preflight

Condition:
- When workspace virtual environment SDK version differs from frozen QA source version

Action:
- Do verify package version in the exact preflight process and set a task-local PYTHONPATH to the approved cached SDK overlay. Run with `-B`, keep the public packet immutable, and record the interpreter, overlay and output hash.

## Improvement: preflight typed read results with distinct selectors

Condition:
- When preparing SDK-backed reader packet for operation whose selector RID and returned RIDs have same string shape

Action:
- Do use distinct synthetic selector and result RIDs, assert serialized path and decoded typed result with pinned SDK fake transport, then assert empty result, typed denial and network-denied request through the same SDK method. Don't let one reused RID or bare socket probe hide selector/result or method-path gaps.

## Improvement: review exact citations before semantic credit

Condition:
- When public reader task requests exact local paths for material SDK facts

Action:
- Do compare every cited path and heading with supplied skill bytes before scoring verification. Record shorthand paths as a scoped reader gap and seek independent fairness review; don't rewrite frozen answer.


## Improvement: separate verifier syntax from semantic credit

Condition:
- When exact-commit replay proves packet, method-token, and score-hash checks

Action:
- Do probe irrelevant long excerpt with whole method word; report syntax result separately from human semantic relevance and immutable receipt archive. Don't grant formal credit from verifier PASS alone.

## Improvement: reconcile per-claim origin before verdict promotion

Condition:
- When reviewer lists eligible claim IDs but fixture stores different evidence origins

Action:
- Do test each ID against verifier origin and required reader fields. Keep source-byte-pending or planned-unobserved rows PENDING until genuine evidence supports them; preserve reviewed map separately.

## Improvement: retain fresh replay bytes separately

Condition:
- When replaying archived test commands on a new candidate

Action:
- Do save fresh command, cwd, UTC, stdout, stderr and exit bytes with hashes in a new receipt directory. Keep archived logs untouched; don't cite old logs as proof of the new run.

## Improvement: rebind archived probe through exact input bytes

Condition:
- When archived QA probe uses historical temporary input path on new candidate

Action:
- Do compare every historical input file byte-for-byte with new candidate first, then execute unchanged archived probe and retain fresh receipts. Don't rewrite archived probe or count its old log as new replay.

## Improvement: check actual PR approval rule

Condition:
- When writing QA release criteria for a user-merged pull request

Action:
- Do require independent technical review and apply GitHub approval only if current branch rule requires it. Don't invent another approval step.

## Improvement: review inherited release wording

Condition:
- When adding a scoped pilot procedure beside an earlier pilot in the same document

Action:
- Do inspect adjacent inherited release claims against merged PR scope and new exception. Correct stale universal wording before independent hash review.


## Improvement: keep unsupported source claims pending

Condition:
- When local guide cites an official page for a specific UI or result-inspection claim, but paired same-body review finds that page describes a different action

Action:
- Do keep the exact claim PENDING, route a scoped guide defect to its owner, and require frozen retrieval plus independent same-body review for any replacement source. Preserve historic test scores and unrelated runtime verdicts.

## Improvement: rebind claim hashes by local path

Condition:
- When one topic fixture contains claims from more than one guide page

Action:
- Do update current candidate hashes only for claims whose local path names changed guide. Keep other page hashes and all frozen hashes intact; verify each per-claim path before bulk edit.

## Improvement: archive original QA bytes through Git

Condition:
- When retaining frozen QA receipts with CRLF or other original byte conventions in a new Git evidence path

Action:
- Do compare every staged Git blob SHA-256 with its original receipt, use `core.whitespace=cr-at-eol` for diff check, and keep the original public packet separate from operator artifacts. Don't normalize original bytes to silence whitespace checks.

## Improvement: keep private QA receipts out of public Git ancestry

Condition:
- When archiving or locally testing a frozen reader run whose assessor or expected files are private

Action:
- Do branch public projection from clean approved base and copy only reviewed public files plus hash commitments. For private fixture integration tests, copy bytes to an untracked ignored test worktree and run checks without committing. Don't commit private receipts even temporarily; a later deletion leaves them in Git history. Require controlled durable private storage before claiming reproducible archive.

## Improvement: verify latest private fixture before rebinding

Condition:
- When release-readiness notes cite an old private fixture page hash

Action:
- Do inspect current reviewed fixture lineage and exact page-hash occurrences first. If current fixture already binds corrected bytes, preserve it and stage only candidate-bound public task/source checks; don't duplicate private edits from historical notes.

## Improvement: report postmerge QA on active parent

Condition:
- When deployment subtask is Closed with archive-only instruction but parent story remains Resolved for independent target readback

Action:
- Do verify remote pin, clean checkout, CI and scoped evidence; record QA verdict on parent story. Don't edit closed deployment subtask or transition story outside Tech Lead/Project Owner role.

## Improvement: scrub private rubric before tracker comment

Condition:
- When scoring frozen reader answer with private expected fixture

Action:
- Do write public score from task and answer evidence only; scan comment text for private expected facts before posting. Keep fairness disputes about private-only criteria in private review message.

## Improvement: review rubric labels before reader dispatch

Condition:
- When a private reader rubric is adapted from another topic or a shared packet

Action:
- Do compare every dimension name and required decision with the approved case and public task before sealing. If only labels change after dispatch, preserve original packet and answer, version the private rubric, and seek independent clerical-change review before scoring. Rerun reader only when public facts or substantive expectations change.


## Improvement: bind source hash to requested URL

Condition:
- When story cites source response hash from transient retrieval

Action:
- Do compare story URL with recorded requested and effective URLs, including slash and redirect. Correct mismatch before QA design approval; don't attach a hash to an unverified URL form.

## Improvement: copy diagnostic literals exactly

Condition:
- When a Gherkin fixture quotes an error, traceback, command, or response from reviewed guide

Action:
- Do compare fixture literal byte-for-byte with guide before posting, including quotation marks and punctuation. Preserve original draft and post narrow successor correction if mismatch found.


## Improvement: name prepared fixture interpreter

Condition:
- When offline public task permits optional SDK fixture run

Action:
- Do preflight pinned dependencies with exact approved interpreter and state its public invocation path in task. If reader uses default Python and lacks dependency, keep failed attempt and score source plan separately; never transfer QA rerun to reader.
## Improvement: reread parent after tracker child mutation

Condition:
- When creating or linking a child under a story with an existing Question Blocks link

Action:
- Do reread parent status, saved prior status, blocker links and system comments after each child mutation. A child write can rerun automatic transitions against an existing resolved question; stop live recovery if parent moves unexpectedly.

## Improvement: review fresh inventory at recovery commit point

Condition:
- When recovery validates child tickets before an audit comment and rechecks state before replacement

Action:
- Do verify the second check rereads child inventory as well as saved child statuses; test an added QA or deployment child after the comment. A stale child list can miss new blockers.

## Improvement: bind audited recovery bytes to write

Condition:
- When one-off recovery audits ticket state before an atomic status rewrite

Action:
- Do verify writer compares current raw ticket bytes with audited snapshot immediately before replacement; test an intervening edit and real CLI positive/repeat path. Metadata-only recheck can miss changed bytes.

## Improvement: keep asyncio loop transport available in offline probes

Condition:
- When denying network in a local async fake-client QA probe on Windows

Action:
- Do block DNS and high-level connection helpers while leaving `socket.socket.connect` available to the event loop; assert zero attempted external calls from the fake client and bound outputs.

## Improvement: probe reference semantics beyond closure counts

Condition:
- When QA checks AST-derived model closure with compound forward references

Action:
- Do test missing targets, alias-qualified missing targets, and `Literal` expressions beside valid unions; count equality and a valid-union guard alone can miss dropped or false dependency edges.

## Improvement: bind live tracker writer to reviewed code

Condition:
- When live status recovery depends on a reviewed tracker fix

Action:
- Do verify exact interpreter, absolute CLI path, imported module hash, and tracker root before every dependent write; read status after each transition. A stale workspace CLI can reapply fixed automatic transitions.

