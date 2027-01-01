# Tech Lead — Improvement Memory

## Improvement: clean generated grooming children before status moves

Condition:
- When one story creates all implementation children from tracker templates

Action:
- Do replace TODO bodies, verify each Contains and paired review/test link, then move creator-owned children New to Open before role reassignment. Keep CodeReview New with distinct reviewer and `DEV Blocks CODEREVIEW` until DEV reaches Resolved; only then reverse blocker to hold DEV closure on independent review.

## Improvement: separate closed design status from pending scope amendment

Condition:
- When a new story follows a closed BA-DES/SA-DES ticket while later WORK amendments revise that design

Action:
- Do verify parent design statuses via CLI for formal DoD, then hold grooming details until exact amendment scope, review and asset ownership are settled; don't report closed design tickets as nonterminal.

## Improvement: validate digest syntax and bytes

Condition:
- When predispatch manifest repeats a shared inventory digest across packet, rubric and comments

Action:
- Do recompute digest from exact inventory file and check 64-hex syntax; matching copied fields can all share one malformed value. Hold dispatch until versioned seal is rebound.

## Improvement: distinguish wire serialization from decoded SDK types

Condition:
- When frozen reader checks typed SDK output against JSON fixtures with string-encoded numbers

Action:
- Do trace wire alias through model alias and serializer to Python type; compare decoded attribute to Python type. Check guide prose for wire-versus-model confusion and keep reader code failure, guide defect, environment block and QA diagnostic separate.

## Improvement: count rubric masks from rows

Condition:
- When independently scoring many cases with per-dimension PASS masks

Action:
- Do compute total PASS count from saved masks before sending summary; don't rely on mental arithmetic. Rehash frozen answer, oracle and score before tracker concurrence.

## Improvement: bind scanner inventory and advisory backend

Condition:
- When reviewing installed-environment vulnerability scanner wrapper using a subprocess

Action:
- Do inspect pinned scanner source for environment overrides to interpreter, dependency source, output and advisory service. Bind subprocess interpreter to inventory interpreter and pin reviewed advisory backend; test mismatched overrides before source approval.

## Improvement: verify scoped link audits from edge evidence

Condition:
- When reader reports local link count and QA supplies separate G1 graph audit

Action:
- Do rehash audit, stage and flow; recompute all-link record digest, focused source/target hashes and reachability from entry page. Check missing-target, outside-root and missing-anchor negatives. Label parser and stage scope; don't promote link resolution to source fidelity or full G1.

## Improvement: repair stale bug tickets from latest frozen evidence

Condition:
- When old reader bug ticket has generated TODO criteria while newer frozen submissions and scorer rulings exist

Action:
- Do compare versioned code and answer hashes, cite latest independent score and technical log separately, remove private-only reader requirements per closed questions, then write concrete AC and Open DoD evidence before developer reassignment and status transition. Preserve frozen packets.

## Improvement: run all bound comparator controls after version change

Condition:
- When versioned host narrows comparator and flow still binds historical control scripts

Action:
- Do inspect each flow-bound control for writes and legacy dependencies before running it. Run safe nonexecuting controls under `python -B`; hold QA gate if a bound script fails on missing legacy gate or tests predicates intentionally moved to semantic review, even when new focused check passes. Never run a script that creates control runtime against frozen candidate. After correction, rehash full flow and rerun focused and applicable bound controls before clearing hold.
- When a guard control creates fixture files, do run it from a separate `.ept/tmp` copy. Check candidate for unbound control residue after all reviewers finish; exact-file cleanup and fresh hash/control readback must precede pre-execution PASS.

## Improvement: prove SDK proxy routing through actual transport

Condition:
- When SDK client builds custom httpx transport and CLI must honor proxy env vars

Action:
- Do test local unresolvable target through controlled proxy CONNECT, plus bypass direct path, across supported SDK versions. Use public SDK Config and stdlib environment proxy precedence. Run mypy with the same installed SDK interpreter as CI, including `Literal` proxy-scheme keys; typeshed may omit a public stdlib helper. Run full suite with installed CLI launchers and dependencies in same isolated interpreter; global launchers can yield false missing-dependency failures.

## Improvement: audit every reader and writer of shared tracker state

Condition:
- When a concurrency fix changes tracker ID counters or CSV indexes

Action:
- Do enumerate all readers and writers of each shared counter and index, then test mixed operations in separate processes. A link-only lock let ticket creation overwrite shared YAML; direct ticket-index truncation made concurrent `ticket_exists` report an existing ticket missing. Use complete temporary writes plus atomic replacement, bounded Windows PermissionError retries on readers and writers, and persistent-denial tests. Preserve monotonic counters under one lock and recover IDs from durable indexes.

## Improvement: check every branch that overrides a serialized exit

Condition:
- When reviewing CLI exception handlers after an envelope and process exit fix

Action:
- Do compare `ErrorSerializer.serialize` return with the final process code in every branch. Probe special `OSError` errno cases: Admin and Filesystem once emitted envelope 9 but returned 7 for errno 11/115, even after their TypeError mismatch was fixed.

## Improvement: keep QA expectations independent of code under test

Condition:
- When approving regression design for a generated operation catalogue or CLI exit behavior

Action:
- Do enumerate expected operations from the SDK contract separately from implementation sets, then compare both; a test parametrized only from the implementation can miss an omitted operation. Distinguish CLI policy denial (exit 8) from SDK HTTP 403 (exit 3), and assert each at its own boundary.
- Do compare case-authoring timestamps and inputs with candidate commits and fixture outputs. If author read implementation first, use a fresh source-only author for missing semantic cases; preserve old cases as historical drafts.

## Improvement: prevent blind-reader oracle leakage through examples

Condition:
- When reviewing blind semantic cases against a complete distributed skill with runnable fixtures

Action:
- Do compare frozen prompts and private oracles with reader-visible examples and fixture assertions. If public task permits multiple valid methods but oracle requires one, don't mark reader FAIL; version user outcome without method IDs and preserve old answer before retry. Require independently authored cases that test transfer, keep required skill assets available, and separate assessor fixture execution from reader scoring. Check each scored adverse case is explicitly prompted and its observed context specified; for SSE cases, name event-field, empty-data, bad content-type, malformed-event, second-read, and closure paths without disclosing exception names or outcomes. Inspect imported fixture top-level code for stdout and side effects before approving exact assessor output contracts.
- Do compare public stage path set both ways against tracked skill blobs plus declared packet; reject extra files, including copied `__pycache__`/`.pyc` that may embed absolute authoring paths. Hash old/new case assets and immutable historical reports against Git, and reject scorer/source files in reader input. For versioned retest packet, compare original inputs and candidate byte for byte; allow neutral topic mapping and uniform answer fields, distinguish source-declared from reader-observed results, and hash answer only after writing. Treat hash-bound draft review as preparation only until authorized runtime, explicit fake-transport success, denial probes and distinct named observers are bound to actual results.
- When a reader rereads one failed dimension, do compare follow-up prompt with original public case. Keep failed dimension, expected wording and prior score out of reader packet; freeze first answer and use a fresh identity before rescoring. Judge reread against frozen rubric and prompted adverse state; don't add exact phrasing or a new incident scenario after seeing answer. Keep original FAIL historical when reread meets rubric.
- When reviewing public correction packet, do prove each instruction against frozen public task/schema or observed synthetic output, compare exact public case IDs, and scan every field for private assessor words. Remove `oracle`, `score` and reviewer-verdict labels even inside negative disclaimers; public packet should state allowed sources only. Rehash new version and obtain separate QA disclosure check before reader handoff.

## Improvement: check mutable page state across whole-batch retries

Condition:
- When a retry wrapper calls a paginated batch with a shared helper or accumulator

Action:
- Do inject a transient failure on page two after page one succeeds, then compare final stdout items with page/item metadata. Reset per-attempt counters or retry pages individually; otherwise failed-attempt pages inflate counts. If page boundaries come from an SDK private iterator, fail closed when that boundary is absent instead of using an item limit that can skip oversized-page records.

## Improvement: verify current status before executing a batch "advance" request

Condition:

- When a batch request says tickets are in status X and instructs "advance to Y", especially for tickets whose children are already terminal

Action:

- Do `get`/`list` every target ticket FIRST; the automatic transition (e.g. dev_story AT-1 `all_children_reach_status`) often already moved them, so X is stale. Do not attempt the requested transition when the ticket is already at or past the target (it fails as invalid); post the DoD-evidence comment instead and report "already advanced by auto-rule".
- Don't trust a per-ticket premise in the request either: the request said DEV-STORY-042 was Blocked, but `get` showed QA. Verify each claimed exception against its own source of truth.

## Improvement: derive a blocked ticket's prior status from its own history comments

Condition:

- When restoring a blocked ticket to its "prior status" and a comment records that prior status

Action:

- Do read the ticket's own status-change comments (the `Updated fields: status=X` rows) and confirm the immediate predecessor; a recorded "Prior status: New" can be wrong when the ticket did New->Open seconds before blocking. Also check the transition map - Blocked->New may not be allowed for that type (unittest Blocked allows Open but not New), which independently proves the recorded claim wrong. Restore to the actual predecessor and post a correction comment.
- Don't create a fake blocking link because the DoD says "remove the blocking link" - a manual block may carry no `Blocks` row (the block was via the bug-sub `Contains` link). Verify with `link list`; if no `Blocks` link exists, state that and skip removal; keep the terminal containment row for lineage.

## Improvement: allocate timestamp-based file identities with exclusive-create retry

Condition:

- When fixing or implementing an identity/filename derived from a second-granular timestamp (e.g. tracker comment id `YYYYMMDD-HHMMSS-author`)

Action:

- Do treat the base id as non-unique: allocate a unique id with a loop that opens the target with exclusive mode `"x"` and, on `FileExistsError`, retries with a numeric suffix, bounded by a max-attempts constant. `"w"` silently truncates an earlier artifact and `exists()`-then-write races under concurrency; only exclusive create is atomic. Use `_` + zero-padded suffix so suffixed ids still sort chronologically after the base and keep `_002 < _010`. Keep the first write at the unchanged base id so existing references stay valid. Anchor the clock in tests by monkeypatching the module's `datetime` symbol to a frozen instance with a `now()` method (importing `from datetime import datetime` binds the symbol, so patching the module attribute is what takes effect).
- Do not trust "the fix writes a new file" alone for evidence; run an isolated end-to-end repro through the real CLI surface plus a live same-second probe, and read back with `get`/`list` to prove both writes are durable.

## Improvement: exclude tests from coverage gate denominator

Condition:

- When reviewing unit coverage of bundled example Python modules under project minimum

Action:

- Do measure executable source with `--omit '*test*.py'`, include standalone fixture runs in same coverage data, and report unavailable runtime modules separately; don't pass a gate from test-file coverage inflating aggregate.

## Improvement: test offline gates for bypass paths before claiming isolation

Condition:

- When reviewing an offline fixture gate built with language-level socket or DNS monkeypatches, or an OS namespace preflight for an independent agent reader

Action:

- Do probe direct IP, UDP sends, child processes and runtime fetch paths as applicable; inspect what the gate actually patches. Describe it as a cooperative fixture guard unless an OS boundary also blocks egress. Do not infer complete network isolation from DNS denial or fixture success.
- Do separate packet approval and author-only blind reader launch from executable fixture acceptance. A preflight guard probe proves only its own process; run reader-authored code under the same observed deny rule and fake transport before case PASS. For multi-branch packets, require a reviewed runner that binds exact IDs, per-branch budgets, same-process deny/positive controls and frozen trace hashes. Keep unexecuted observation fields null; reasoning may support decisions but not execution claims. Require separate observed controls for any child, browser or native path used.
- Do verify the actual reader entrypoint runs under the probed namespace, UID and mounts, then hash its answer and inputs. Treat external agent web/search/browser/MCP and outer exec as separate capabilities; require an enforced, recorded orchestrator tool allowlist before dispatch. A chroot probe or prompt restriction cannot revoke agent tools outside the process.
- When current reader procedure makes activity records optional, do separate semantic scoring from a staged packet's explicit host-enforcement claim. Pass packet byte integrity independently; hold dispatch under that packet until its claimed outer boundary is demonstrated, or require a reviewed packet revision that states the narrower boundary.

## Improvement: bound paged SDK calls by requests, not returned items

Condition:

- When reviewing a Foundry SDK `ResourceIterator` loop with a finite item cap

Action:

- Do inspect `PageIterator` behavior for empty pages and repeated tokens. An `islice` item cap can issue unlimited requests when pages stay empty. For a hard budget, call the paged method once per page, read its already fetched `.data` and `.next_page_token` without iterating, and cap requests, items, wall time, and repeated cursors. When SDK timeout requires positive integer seconds, stop before a request if less than one whole second remains; recheck deadline after the response and mark returned data partial on overrun. Do not claim a blocking request can be forcibly preempted.

## Improvement: verify epic auto-transition Open->In Progress premise before expecting cascade

Condition:

- When asked whether an EPIC should auto-advance to Resolved/Done after all linked DEV-STORYs reach terminal, and the EPIC current status is Open

Action:

- Do check the epic type's automatic_transitions: the Open->In Progress rule (AT-2 `first_child_reaches_status`) is a SEPARATE rule from In Progress->Resolved (AT-1 `all_children_reach_status`) and Resolved->Done. If the EPIC is stuck in Open, AT-2 did not fire (stories advanced before the epic left Open, or the trigger was never evaluated); AT-1 cannot fire while the epic is Open. Do NOT manually transition the EPIC to manufacture the cascade; report the Open stall and let Architect/BA execute Open->In Progress first.
- Do enumerate ALL EpicLink DEV-STORY statuses before predicting Done: EPIC-009 all 8 stories (030-037) Closed (could proceed In Progress->Resolved->Done) but EPIC-010 has DEV-STORY-026 (QA) + DEV-STORY-029 (QA) non-terminal so must NOT advance regardless of the Open stall.

## Improvement: use PowerShell single-quoted strings for tracker comment --text with \n

Condition:

- When posting a tracker comment body/answer via `comment create`/`comment update` from PowerShell, especially with Markdown backticks, paths, or hashes

Action:

- Do pass `--subject` and `--text` as PowerShell single-quoted strings, doubling embedded apostrophes, and keep `--author` outside both quoted arguments. Never use double-quoted Markdown backticks: PowerShell interprets them as escapes, which can swallow `--author` and stop comment creation. Read back every comment with `comment get` and check exact technical literals.
- Do fix a broken comment in place with `comment update <ticket> <comment-id> --subject '...' --text '...\n...' --author <role>`, then verify the body with `comment get`.
- Do NOT put apostrophes (e.g. "doesn't", "ticket's") inside a single-quoted '...' `--text`; the apostrophe closes the string, PowerShell drops to a `>>` continuation prompt, the command never completes and no comment is created. Rewrite with no apostrophes or double the apostrophe (''); never retry blind - first run `comment list` to confirm the comment was not created, then `kill_terminal` the stuck shell before re-posting.

## Improvement: verify explicit child relationship links after ticket creation

Condition:

- When creating or reviewing implementation-child links while the child `parent` field is set

Action:

- Do read the current `type-info` and ticket instructions first, then verify only links required for that child type with `link list`. Do not impose `ParentChild` on DEV-STORYs when the live rule requires `Contains` plus `EpicLink`; their `parent` field does not make `ParentChild` mandatory. For implementation subtasks, verify required `Contains`, review, and blocking links against the live workflow before advancing.

## Improvement: verify TESTCASE deliverable line anchors against the committed skill before approval

Condition:

- When approving a TESTCASE set whose content-accuracy cases cite specific line ranges of a static documentation skill (e.g. `.claude/skills/foundry/SKILL.md`), and the deliverable was authored against the working tree or an earlier blob

Action:

- Do verify every cited line anchor against the committed blob (`git rev-parse --short HEAD` + line counts + heading/table grep) before approving; section-level anchors matched exactly but inner-table/paragraph anchors drifted 1-8 lines in ~10 of 24 cases (KNW-TC-002 cited L12-37 vs actual L14-38; KNW-TC-003 L43-63 vs actual L44-65; KNW-TC-005 widgets row L60 vs actual L63; KNW-TC-010 datasets block L77 vs actual L85; KNW-TC-014 READONLY prose L151 vs actual L158). Also cross-check expected-value counts in the Test data table against the actual artifact (KNW-TC-002 title says "22 concept rows", actual 23). Content assertions were all accurate — classify as P3 non-blocking with an executor note ("treat anchors as approximate, verify content within the named section"), and keep the approval gate PASS unless a case references non-existent content.

## Improvement: verify skill deliverable presence before approving namespace CLIs

Condition:

- When reviewing a DEV sub-task for a new namespaced CLI/skill, and the DESIGN component breakdown lists "Claude skill and launcher for {namespace}"

Action:

- Do `git ls-tree -r --name-only {commit}` and grep for `.claude/skills/{namespace}/` before approving; prior namespace commits (62c269f connectivity/media-sets, 0c88063 sql_queries/streams) always ship SKILL.md + thin launcher in the DEV commit. Missing skill dir = P1 deliverable gap → Correction, even when the CLI code itself is fully approved. Cite DESIGN component-breakdown + story title + precedent commit as evidence. Also verify `pyproject.toml` package-data covers the metadata-allow-list.md and ruff E402 scope for the new namespace.

## Improvement: separate review-request test-count claims from actual count

Condition:

- When the reviewer reads a DEV review-request comment claiming a test count (e.g. "27 tests")

Action:

- Do count `def test_*` occurrences in the test file before citing the count; developer comments can misreport counts (this batch: checkpoints claimed 27, actual 25; data-health claimed 25, actual 27). Classify as P3 cosmetic, cite the actual count.

## Improvement: note SDK plain-int alias args as server-side-boundary only

Condition:

- When reviewing a CLI whose DESIGN says an int option has documented bounds (e.g. `--limit` "default 10, maximum 100") but the SDK model is a plain `int` alias (no Annotated bounds) and the CLI applies only `type=int`

Action:

- Do record the bound gap as P3 non-blocking follow-up (server enforces; graceful exit 1 via BadRequestError→exit 1), and state both the CLI-level and SDK-level verification evidence in the review comment. Do not make it a Correction unless the missing bound skips validation before side effects.

## Improvement: verify reviewer ADR claims against code before fixing

Condition:

- When addressing a code-review finding that cites an ADR (e.g. "ADR-004 says errors go to stderr")

Action:

- Do read the cited ADR section directly before applying the fix; reviewers occasionally cite the wrong ADR number or invert the rule, and blindly matching their wording propagates the error.

## Improvement: flip tests asserting the bug when fixing correctness findings

Condition:

- When a code-review finding flags a correctness bug (e.g. wrong stream, wrong exit code) and the existing unit test asserts the buggy behaviour

Action:

- Do update the test in the same commit so it asserts the ADR-correct behaviour; do not leave the test enforcing the bug and creating a regression trap for the next reviewer.

## Improvement: after a ^C-interrupted `;`-chained comment batch, verify duplicates before retrying

Condition:

- When a `;`-chained `comment create` batch in one terminal call returns `^C` (interrupted), then the terminal exits non-zero without showing the create result

Action:

- Do `comment list <each-ticket>` to check what actually posted; the interrupted batch commands often COMPLETE server-side and create the comments anyway, so an immediate one-at-a-time retry duplicates them (this batch: DEV-046 got two identical correction comments, 180608 + 180614). Mark the extra as SUPERSEDED via `comment update` (do not delete) and keep the earliest as canonical. For the rest of the batch run one `comment create` per terminal call to avoid the ^C ambiguity (DEV-050..055 done one-per-call, zero duplicates).

## Improvement: verify blocking link exists before trying to remove it, and trust AT-5 for terminal-source blocks

Condition:

- When closing a ticket whose DoD says "remove the blocking link" or "no active is-blocked-by links", OR when advancing a ticket that is blocked by another ticket nearing a terminal status

Action:

- Do `link list` on the source AND target tickets before assuming a `Blocks` link exists; in this repo link topology is inconsistent (some codereviews only carry `ParentChild`, others carry `DEV Blocks CODEREVIEW`). Only remove a link that is actually a blocking relationship; if none exists, note "no blocking link present" and skip the removal step.
- Do NOT expect the `Blocks` link record to be deleted when the source ticket reaches a terminal status — AT-5 clears blocks *semantically* (the link row stays). Verify "not blocked" by attempting the transition, not by re-running `link list` and looking for the row to vanish.
- Do ignore child-level `Blocked=Yes` flags when validating a parent story for closure: a closed child (e.g. CODEREVIEW-013) can still show `Blocked=Yes` because its own inbound `Blocks` link (e.g. DEV-013 → CODEREVIEW-013 LINK-00490) targets the child, not the story. Run `link list <child-id>` to confirm the link's target is the child itself; it does not block the parent. Parent closure only requires no `Blocks`/`Question`/`DependsOn` links on the story.
- Do EXPECT to manually restore the parent after a QUESTION approval gate: AT-5/AT-6 do NOT auto-restore the Blocked parent even when the question reaches terminal status AND its Blocks link is removed (confirmed four batches: TESTCASE-013/014, TESTCASE-015/016, TESTCASE-017/018). Sequence: post approval + Answer comments → transition question to Closed → remove the Blocks link (keep the Question link) → transition the parent Blocked→prior status. Do not wait for the automatic rules.
- Do verify which of the two QUESTION→parent links is the actual `Blocks` row before removal: the user/brief may label the wrong link ID (this batch: brief called LINK-00597/00599 "Blocks", but recon proved LINK-00598/00600 were Blocks and 00597/00599 were Question). Trust `link list` output, not the brief's link labels.

## Improvement: probe SDK kwarg names against real installed signatures before approval

Condition:

- When reviewing a namespace CLI whose OP_SPECS arg names are expected to map 1:1 to SDK kwargs, and the mock-driven unit tests pass

Action:

- Do check the exact installed SDK version and the frozen source commit before accepting a MockTransport run; a customer-input SDK checkout may have moved ahead of the frozen release, so rerun without a checkout `PYTHONPATH` when the approved version is installed.
- Do `inspect.signature` every op with structured/JSON args against the INSTALLED SDK (not the vendored docs) and run a small runtime probe with valid-shaped inputs through the real SDK wrapper; a mock test asserting the wrong kwarg (e.g. `filters=` instead of SDK-required `file_import_filters=`) passes while the real call fails at validation. This batch caught a P1 (connectivity file_import create/replace can NEVER succeed — `ValidationError: file_import_filters Missing required keyword only argument`) only via the runtime probe; the vendored DESIGN table also carried the wrong arg name. Also probe pydantic `validate_call` extra-arg behavior before calling an extra flag a defect: `maybe_ignore_preview` strips unknown `preview` kwargs with only a UserWarning, and `validate_call` default is `extra='ignore'` — both downgrade what looks like a runtime error to a doc-only mismatch (P3).
- Do also check the SDK's per-op explicit `attribution` kwarg against the global `ATTRIBUTION_VAR` context header (http_client applies `attribution` header to ALL requests from the context var); an unreferenced per-op kwarg is usually P3 cosmetic when the context-var path satisfies the requirement.
- Do probe nested resource clients that are `cached_property` mounts by importing the resource module directly (`foundry_sdk.v2.widgets.release.AsyncReleaseClient`), NOT via `AsyncWidgetSetClient.Release.<method>` — the attribute is a `cached_property` object, so `inspect.signature`/`getattr` on it fails (`AttributeError: cached_property object has no attribute`). Discover the mount via `inspect.getsource` of the parent client's `__init__`/`cached_property`, and check `dir()` on the *module* (client classes live in per-resource modules, not exposed as top-level package attrs). (Batch 25: verified Release.delete/get/list this way; also confirmed instance-only attrs mean `dir(AsyncWidgetsClient)` prints nothing.)
- Do write runtime ACL probe scripts using the EXACT documented CLI flag surface (required kwargs as `--flag`, positionals positional, `-json` suffix for JSON args). A probe that passes a required kwarg positionally (e.g. `settings` JSON as positional on `set-widget-set-by-id`) fails with exit 1 at input validation BEFORE the ACL decision, masking the write-block (exit 8) you are trying to prove. Assert exit 8 for writes and ACL-pass (config/network error) for reads in the same probe run.

## Improvement: verify epic auto-transition premises by enumerating all same-link siblings

Condition:

- When asked to verify whether an EPIC auto-transition (In Progress → Resolved) should fire after a DEV-STORY closure, especially when the request asserts the closed story was "the last one"

Action:

- Do `link list` the EPIC and `get` every DEV-STORY linked via EpicLink BEFORE predicting the cascade; the rule fires only when ALL linked DEV-STORYs are terminal, not when the most-recently-closed one is. Treat a user-supplied "all siblings done" premise as falsifiable — this task found 3 of 4 siblings (QA/Grooming/New) still non-terminal despite the premise.
- Don't manually transition the EPIC to manufacture the expected state; report the actual sibling-status matrix and let the auto-rule condition fail loud.

## Improvement: ground backward-compat closure claim on additive-skill evidence checklist

Condition:

- When a DEV-STORY closure DoD asks "backward compatibility guaranteed OR new major version increased" for a NEW namespaced skill/CLI added to an existing multi-namespace CLI repo

Action:

- Do verify four concrete code facts BEFORE writing the determination comment and keep version unchanged only if all hold: (1) pyproject [project.scripts] appends the new entry point without removing/renaming any prior one; (2) the new CLI imports only `common.*` shared infra (consume-only) and imports nothing from sibling namespace CLIs; (3) shared-infra diffs are purely additive (e.g. a new verb appended to the `_WRITE_VERBS` frozenset plus a regression test) with no existing symbol removed, renamed, or re-behaved; (4) a test asserts the operation-count contract (`len(cli.OP_SPECS) == N`). Absent any Incompatible API change, no major bump is required (SemVer additive). Cite each fact inline in the closure comment so the determination is falsifiable, not boilerplate.
- Do count OP_SPECS entries by AST-walking the `OP_SPECS: tuple[OperationSpec, ...]` AnnAssign and counting its `_op(...)` Call elements (resource/operation are the first two literal args). Naive tuple-element/regex counting over-counts nested per-op argument tuples (probe returned 6/35 instead of 5/15 in DEV-STORY-015/016 closure). Read the catalog's definition style before probing.
- Don't rubber-stamp "additive and backward-compatible" from the ticket title alone — reviewers can't tell a real review from a templated one.

## Improvement: prefer best-effort optional imports for SDK exception mapping

Condition:

- When mapping third-party SDK exception types to project exit codes and the SDK may not be installed in every environment (CI, unit tests, lightweight runners)

Action:

- Do wrap the SDK import in try/except inside a registration helper that returns a base mapping plus SDK additions; document HTTP status classification as the primary fallback so reviewers understand the layered design.

## Improvement: obey nested preflight ordering

Condition:

- When repo or developer instructions require loading a role file before work, and that role file may contain stricter preflight rules

Action:

- Do read the required role file as a single-purpose first command. Do not batch it with AGENTS skill-index reads, repo scans, or other setup. If it reveals a stricter memory preflight, immediately read only the memory skill and memory file before any user-facing update, skill-index read, workflow/ticket read, parallel batch, or task analysis. If the first action already violated this, state the slip briefly, stop all task-context reads, load the missing memory preflight alone or in a memory-only pair, then continue from the strictest remaining gate.

## Improvement: honor tracker-forbidden review mode

Condition:

- When tech-lead workflow requires ticket-helper/tracker steps but user explicitly forbids tracker operations

Action:

- Do state tracker gate is skipped due user constraint, then perform bounded repo/doc review only; don't create, search, update, comment, link, or transition tickets.

## Improvement: stop tracker integrity repair when helper has no approved write path

Condition:

- When tracker metadata is malformed and the user forbids direct tracker file access, while `ticket-helper` reports that documented CLI commands validate before they can repair the malformed record

Action:

- Do make one narrow follow-up asking `ticket-helper` for any approved data-integrity repair path; if it still reports none, stop and report blocked with exact failed command, exit code, unchanged tickets/comments/files, and verification not run.

## Improvement: keep ticket-helper as sole executor for constrained ticket workflows

Condition:

- When user explicitly requires `ticket-helper` for all ticket data and operations, especially for close/unblock/restore workflows

Action:

- Do delegate retrieval, workflow checks, link changes, field/body updates, comments, status transitions, and final verification to `ticket-helper` in one bounded task; ask helper to report before/after status, exact tracker actions, link ids/types, changed fields, evidence comments, transition result, blockers, and file paths. Don't run tracker commands or inspect tracker internals locally.
- Do provide an explicit `time_spent_hours` value before asking `ticket-helper` to resolve subtask tickets whose DoD requires time reporting; don't make the helper stop and ask/infer time after approval evidence is already recorded.

## Improvement: close design tickets with explicit evidence gaps covered

Condition:

- When closing a DESIGN ticket after manager verification flags missing DoD evidence

Action:

- Do add concise tracker comments for each named evidence gap before closing: document-index impact (updated or no update needed with reason), responsible-person mapping from available resources and child assignees, active blocker check, and terminal transition result.

## Improvement: stop when required ticket-helper cannot spawn

Condition:

- When a ticket workflow explicitly requires `ticket-helper` subagent-only access and subagent spawning fails because the agent thread limit is reached

Action:

- Do reuse an existing completed/open `ticket-helper` with `send_input` when one is available, or resume a prior closed `ticket-helper` only if needed; if fresh spawn, reuse, and resume all fail, report blocked with exact failures and unchanged tracker state. Don't bypass the user constraint by reading tracker files or running tracker commands locally.

## Improvement: honor an explicit batch-stop instruction before planned tracker writes

Condition:

- When the user says to finish the current batch, stop investigating, or do not start new work after a workflow stage has completed

Action:

- Do stop before creating planned child tickets or advancing further; perform only the minimum documented CLI readback needed to verify durable story and child state, then report the next gate and blockers.

## Improvement: treat vague child AC as readiness blocker

Condition:

- When checking Grooming -> Development readiness and DoD requires child subtasks ready with criteria covering named scope or edge constraints

Action:

- Do compare each child task's concrete AC against every named scope item; block readiness when AC says generic or representative coverage where full coverage is required, even if ticket description has broader intent.

## Improvement: separate commit review from dirty workspace fixes

Condition:

- When re-review asks about a named correction commit and workspace has uncommitted changes touching same files

Action:

- Do verify findings against committed blobs first. If imports, tests, lint, or type checks can pass because of untracked/unstaged files, run clean archive/worktree validation of the named commit before approving. Report current-workspace results as contaminated when later local files change outcome; don't approve commit-only review based on unstaged or untracked fixes.

## Improvement: make iterator tests consume stream

Condition:

- When review checks iterator handling for streaming, binary download, or SDK pagination paths

Action:

- Do verify the real SDK return protocol first (`inspect.signature`, awaitable check, `__aiter__`, cursor attrs), then use a test double that consumes the iterator with the same protocol as production; don't accept dict/page-envelope mocks or wrapper-call assertions when production returns an async iterator because they can hide broken async iteration and pagination metadata.
- Do verify the public streamed-response surface before designing header propagation. If no public headers accessor exists, pass `None` to bounded-download metadata inputs and test unknown-length probing; don't reach through private fields such as `response._response`.

## Improvement: set dev_story resolution before Resolved->Closed; closure needs no separate PO status

Condition:

- When advancing a dev_story from Resolved to Closed and the `instructions` say "Set resolution (Done/Canceled)", or when a closure DoD lists Tech Lead + Project Owner as responsible roles

Action:

- Do set resolution via `update <id> --field resolution=Done --author tech-lead` BEFORE transition; `--field` requires `key=value` format (no separate `--value` flag). Then post a closure evidence comment mapping every DoD criterion to concrete evidence, then `update --status Closed`.
- Do NOT force Close for a genuine PO gap, but also do NOT invent a PO gate that doesn't exist: dev_story Resolved->Closed has NO separate "waiting for PO approval" status. PO approval is embedded in the closed deployment QUESTIONs (publication/credential/scope approvals) or the closed feature-design QUESTION (e.g. QUESTION-163 approving BA-DES-013); if that question is already terminal, do NOT create a new QUESTION for the closure. Precedent: DEV-STORY-027/038/040/056 all closed ~Resolved->Closed by tech-lead. If all sub-tasks (incl DEVOPS + BUG-SUB) Closed, all QUESTIONs terminal, deployment verified live, release_notes populated, all links registered, no Blocks links, and resolution set, Close is legitimate for the responsible role that owns the ticket.
- Do ground adjacent deployment-stage (Deployment->Resolved) closures with QA execution-log evidence + live HEAD reachability; note `DEVOPS (if exists) N/A` when content-only stories have no DEVOPS child.

## Improvement: enumerate dev_story children by parent, never by id-offset guess

Condition:

- When validating a dev_story for closure and its child tickets carry ids offset from the story (e.g. the DEVOPS child of DEV-STORY-041 is DEVOPS-032, not DEVOPS-041)

Action:

- Do enumerate children with `list --parent <story>` and assert every returned child is terminal; the DEVOPS child id is NOT the story number. In this repo DEV-STORY-NN -> DEVOPS-(NN-9) for NN 41..55 (DEVOPS-032..046). Do not assume `DEVOPS-NN` exists or reuse a sibling story's DEVOPS id.
- Do close a batch of dev_story tickets one story at a time with a single driver that per story does: get + `list --parent` + `link list` -> guard (all children terminal, no `Blocks`/`Question` link, release_notes non-empty) -> `update --field resolution=Done` -> `comment create` evidence -> `sleep ~1s` -> `update --status Closed` -> `get` readback, treating every process exit code as the source of truth. Posting the evidence comment and the status update as SEPARATE invocations with a short gap yields distinct comment ids (the next-write "Ticket updated" auto-comment is what collides on a same-second double write).
- Do treat a story-level `DependsOn` edge only as outbound (other stories depend on it) and never as an inbound blocker; a `DependsOn` from DEV-STORY-055 -> 041..054 does not block 041..054 closure.

## Improvement: keep review commands shell-native

Condition:

- When environment detection says PowerShell or Windows and review needs git diff, line extraction, temp validation, or file comparison

Action:

- Do use PowerShell-native constructs such as `ForEach-Object`, temp files, or separate `git show` reads; don't use POSIX process substitution or shell syntax that PowerShell rejects.
- Do delimit interpolated variable names before colons (`${path}:...`) and test smart punctuation through Unicode code points; don't place curly apostrophes inside single-quoted PowerShell regex strings.

## Improvement: package verified scope without reopening discovery

Condition:

- When manager supplies architect-verified scope and asks for a bounded readiness package without tracker access

Action:

- Do reuse supplied evidence, verify only missing implementation contracts such as exact SDK signatures, and return title, description, catalog, acceptance criteria, paths, risks, and transition evidence in one response. Don't reopen broad architecture discovery or mutate tracker/repo deliverables.

## Improvement: test packaged ACL policy outside repository cwd

Condition:

- When a namespace CLI depends on metadata allow-list files or other policy assets loaded by relative path

Action:

- Do test metadata-only decisions from an empty working directory against the installed or archived package. Verify every required policy asset is packaged and resolved independently of repository cwd; don't accept a repo-root test that passes only because `.ept/docs` exists nearby.

## Improvement: probe parser failures through console boundary

Condition:

- When reviewing a CLI whose requirements say every error must use a structured stdout envelope

Action:

- Do run missing-command, missing-positional, invalid-choice, and invalid-type probes through the real console boundary. Assert JSON on stdout and the required exit code; don't rely on happy-path parser unit tests because `argparse` can exit before application error handling.

## Improvement: classify local destructive commands in ACL design

Condition:

- When a namespace adds a local-only command that mutates files or persisted state, such as `session purge`

Action:

- Do verify the command's verb is classified as a write by `AccessControlGuard`, include it in namespace and operation policy keys, and test read-only and metadata-only denial before filesystem mutation. Don't assume SDK operation catalogs cover local commands.

## Improvement: verify the in-flight correction landed before approving gated cases

Condition:

- When approving a TESTCASE set whose launcher/packaging cases are conditioned on an in-flight CODEREVIEW P1 correction (e.g. a missing `.claude/skills/<ns>/` skill deliverable), and the mission brief says the correction "has landed"

Action:

- Do `git log --oneline -3` + `git ls-tree -r --name-only HEAD -- .claude/skills/<ns>` + `git status --porcelain` first; confirm the skill dir is committed at the named HEAD before declaring the launcher cases valid and unconditional. Also verify the correction actually shipped with the expected contract (SKILL.md present, launcher thin/reexports packaged interfaces) rather than accepting the brief's claim. This approval gate (TESTCASE-019/020) confirmed f63a12c contains both skills and rechecked the deliverable's source-baseline note (which still said "in flight") was stale relative to HEAD — no correction to the deliverable was needed because the cases' precondition text is satisfied.

## Improvement: verify JSON-suffixed CLI inputs against SDK scalar aliases

Condition:

- When grooming a generated-SDK CLI design that names an option `--*-json` or assigns it an object/list shape

Action:

- Do inspect the authoritative SDK model alias and validate a representative value before approval; block readiness when the design requires an object but the SDK contract is scalar, because DEV and UNITTEST would otherwise encode incompatible behavior.

## Improvement: verify catalog required/optional marking against installed SDK signatures

Condition:

- When reviewing a namespace CLI whose OP_SPECS marks SDK arguments optional/required, or when a design table and vendored SDK source disagree with the installed SDK

Action:

- Do probe the installed SDK with `inspect.signature` (`required` marker / `Parameter.empty`) for every catalog entry carrying JSON or structured args; treat `required=True` in the installed SDK as authoritative even when DESIGN and vendored docs both list the arg optional (this review caught `build.search.where` mis-marked optional — runtime degrades gracefully to exit 1 via pydantic `ValidationError`, but the spec contract is wrong).
- Do classify spec-only mis-statements with graceful runtime failure as non-blocking follow-up (recorded on the review comment, not a Correction); reserve Correction for behavior that produces wrong exit codes, leaks secrets, or skips ACL. If the mis-statement changes exit-code class or skips validation before side effects, then it is blocking.

## Improvement: close review chains in block-removal-first order

Condition:

- When closing an approved CODEREVIEW whose paired DEV sub-task sits in Resolved with a bidirectional Blocks pair

Action:

- Do order the closure chain: (1) remove only the inbound `CODEREVIEW -> DEV` Blocks link, (2) close the CODEREVIEW, (3) `link list` the DEV to confirm no is-blocked-by rows remain, (4) close the DEV (Resolved→Closed DoD = "not blocked"). Preserve the outbound DEV→CODEREVIEW Blocks row and all RelatesTo links; both chains (013/014) closed cleanly with this order, re-confirmed for 015/016.

## Improvement: rule out FOUNDRY env leakage before calling test failures defects

Condition:

- When an independent review test run fails with exit-code/ACL mismatches (e.g. writes returning exit 8 instead of 0) that contradict the developer's reported pass

Action:

- Do run `Get-ChildItem Env:FOUNDRY_AGENTIC_CLI_*` (or `env | grep FOUNDRY`) before suspecting the code; a leaked `FOUNDRY_AGENTIC_CLI_METADATA_ONLY=true` or `..._READONLY=true` in the shell makes the ACL correctly block every write op. Clear the leaked var and re-run — 16 of 16 failures were environmental (ACL defense working as designed), not defects. Document the leaked-var root cause in the review evidence comment so the reviewer's due diligence is falsifiable.

- Do re-confirm the same order for 017: link remove LINK-00577 (CODEREVIEW-017 -> DEV-017) exit 0, CODEREVIEW-017 Corrected -> Closed, link list DEV-017 showed only the outbound LINK-00576 Blocks row left, DEV-017 Resolved -> Closed exit 0. Note: the fix itself was verified in the working tree (uncommitted, HEAD 62c269f); flag commit-at-next-checkpoint in the approval comment, not as a blocking finding.
- Do re-confirm for 019/020 (2026-08-10, commit f63a12c): link remove LINK-00619 (019) and LINK-00638 (020) exit 0; CODEREVIEW-019/020 Corrected -> Closed with resolution=Done after posting the re-review evidence comment first (Closed DoD requires "re-review findings documented as a comment"); link list DEV-019/020 then showed only the outbound Blocks rows (LINK-00618/00637); DEV-019/020 Resolved -> Closed exit 0. Full regression re-verified independently at 1276 passed before approval.

## Improvement: resolve title-vs-evidence mismatch at closure via documented corrected surface

Condition:

- When closing a dev_story whose title/description contradicts downstream verified evidence (e.g. DEV-STORY-017 title says "15 operations", comments and release_notes and CODEREVIEW/DEVOPS probes establish 20)

Action:

- Do close on the verified evidence: confirm the corrected surface was independently cross-checked (architect three-source count, CODEREVIEW SDK-probe approval, DEVOPS installed-wheel probe), then state the corrected number and the mismatch explicitly in the closure evidence comment. Do not reopen the story or block closure for a stale title. (DEV-STORY-017/018 closed Resolved -> Closed 2026-08-10 with resolution=Done, closure comments 20260810-144913-tech-lead on both.)

## Improvement: verify documentation-skill reviews with the authored check scripts, not only the review-request claims

Condition:

- When reviewing a documentation-only DEV deliverable (e.g. the `foundry/` knowledge skill) whose review-request comment cites pre-review facts (file size, lint status, operation counts, N/N check results), and a verification script exists in the repo (e.g. `misc_dos/verify_skill_023.py`)

Action:

- Do re-run the author's own check scripts and an independent AST count against the committed blob (not the working tree) before approving; confirm `git diff HEAD -- <skill dir>` is empty so the review targets the same content UNITTEST-023 verified. This batch: `misc_dos/verify_skill_023.py` re-ran 46 checks / 0 failures and `misc_dos/count_ops_023.py` independently confirmed 351 implemented ops — both matched the review-request claims, so CODEREVIEW-023 approved with full independence. For content that cross-references ADRs (auth/ACL/TOON/exit codes), read each cited ADR file directly instead of trusting the skill's paraphrase — confirmed ADR-006/007/004/001/002/005 match Section 4/5/6/7 wording exactly. (Batch 29: CODEREVIEW-023 closed 20260811-044953-tech-lead, DEV-023 closed 20260811-045630.)

## Improvement: close duplicate QUESTION tickets via New→Duplicated with a RelatesTo link and evidence comment

Condition:

- When a QUESTION ticket (New, unassigned) is determined to be a duplicate of an already-answered QUESTION (same parent scope, same evidence base, all proposed options covered by the prior answer)

Action:

- Do verify duplicate-ness from ticket bodies (not just titles): same parent ticket, same reporter finding, same SDK evidence, and the prior answer resolving all listed options; post an evidence comment documenting the duplicate determination and the authoritative prior answer (e.g. QUESTION-043 answer 20260811-004954-tech-lead); create a `RelatesTo` link from the duplicate to the original (link id reported by the CLI — this batch LINK-00698); then transition `New → Duplicated` (allowed per question type-info, terminal). No Blocks link exists and no unblock is needed when the parent is already Closed (DEV-022 was Closed, resolution Done) — do not fabricate a blocking relationship. Leave the assignee unset rather than force-assigning when the ticket was never assigned. (Batch 29: QUESTION-042 closed Duplicated 2026-08-11, evidence comment 20260811-044947-tech-lead.)

## Improvement: answer SDK-drift QUESTIONS by re-probing installed AND vendored surfaces

Condition:

- When a QUESTION asks for a decision on a catalog whose DESIGN count conflicts with the installed SDK (schema drift), and the design was validated against an older vendored snapshot

Action:

- Do probe BOTH the installed SDK (`inspect.signature` on every resource client mounted by the namespace `_client.py`) and the vendored snapshot (list files + class methods) before deciding; resolve nested clients via the `cached_property` mount pattern and check `with_raw_response`/`ResourceIterator` return protocols for paged ops. Then correct the operation count to the authoritative installed surface per the established pattern (streams 17→15, connectivity 15→20, data-health 4→6, widgets 12→8) and record the corrected count on the blocked DEV and UNITTEST tickets so implementers don't trust the stale DESIGN count. Exclude newly-introduced SDK resources (e.g. DevModeSettingsV2) absent from the design as out-of-scope — that is a future story. (Batch 23: QUESTION-043 answered 20260811-004954, closed, LINK-00677/00678 removed, DEV-022/UNITTEST-022 stayed New with 8-op comments 20260811-005030/005035.)

## Improvement: remember question-type transition path and resolution-field absence

Condition:

- When closing a `question` ticket through In Progress (e.g. answering an addressed decision), or when setting resolution on terminal transition

Action:

- Do obtain current type-info and transition maps before each question transition. If Resolved instructions require a resolution field absent from the question allowlist, escalate the conflict instead of skipping the instruction or assuming `--status Closed` suffices. Verify allowed transitions from current CLI output; historical transition maps may differ.

## Improvement: close dev_story Resolved tickets with evidence comment first, resolution field, preserved child Blocks links

Condition:

- When closing a `dev_story` from Resolved whose Resolved instructions say "Set resolution (Done/Canceled)" and "IF blocker link exists AND blocker resolved THEN remove the blocking link", and whose child CODEREVIEW sub-task shows `Blocked=Yes` from a preserved DEV→CODEREVIEW Blocks link

Action:

- Do run `workflow transitions dev_story Resolved` and `type-info dev_story` first (Closed must be allowed; `resolution` must be in optional_fields), then post the closure evidence comment with the `--author` role explicit, then `update --field resolution=Done`, then transition to `Closed`, and finally `get` the story to confirm persisted `Closed` + `resolution=Done`. Verify story-level link list has no Blocks/DependsOn/Question entries before closing; do NOT remove the child-level DEV→CODEREVIEW Blocks links (LINK-00656/00675 for 021/022) — those target children whose sources are Closed and are preserved by established pattern (013→022 closures); the child `Blocked=Yes` flag is a terminal-status artifact, not an open blocker. State the catalog correction (e.g. widgets 12→8 via QUESTION-043) explicitly in the closure evidence comment when title/release_notes are stale. (2026-08-11: DEV-STORY-021/022 closed Resolved→Closed, resolution=Done, evidence comments 20260811-043421/043435-tech-lead, both transitions exit 0, 19 links each unchanged.)

## Improvement: close feature Resolved tickets by verifying child QUESTION answers and blocking-link absence before resolution

Condition:

- When closing a `feature` ticket in `Resolved` (auto-entered when all linked DEV-STORYs reach terminal), whose Resolved instructions require reviewing linked QUESTION answers, setting resolution, checking blockers, and transitioning to Closed

Action:

- Do enumerate ALL children and links first via ticket-helper: `list --type dev_story --parent <feature>` (expect N/Closed), `list --type question --parent <feature>` (expect all terminal), and `link list <feature>` (expect only Contains/ParentChild to stories, FeatureContains to EPICs, and inbound RelatesTo — no Blocks/DependsOn/Question rows). Retrieve every QUESTION child's answer comment (subject + body) and incorporate the decisions into the closure evidence comment BEFORE transitioning. Sequence: post closure-evidence comment (author explicit) → `update --field resolution=Done` → `update --status Closed` → final `get` to confirm persisted `Closed` + `resolution=Done`. The tracker exposes no `transition` subcommand — status changes go through `update <id> --status <status>`. Feature type's `optional_fields` includes `resolution` (unlike `question` type). (2026-08-11: FEATURE-001 closed Resolved→Closed, resolution=Done, evidence comment 20260811-093056-tech-lead; 23/23 stories Closed, 5/5 QUESTIONS Closed, 55 links no blockers; answer comments QUESTION-001..005 incorporated verbatim.)

## Improvement: bound immediate-closeout diagnostics

Condition:

- When user requests immediate closeout before tracker-helper or long-running checks finish

Action:

- Do stop pending helpers, run only short read-only probes, report exact exit codes and dirty-worktree contamination, and don't claim fixes or ticket unblocking without verification.

## Improvement: report helper lifecycle when immediate closeout interrupts tracker gate

Condition:

- When an immediate-closeout request interrupts a required ticket-helper read before it returns

Action:

- Do report helper spawn, wait timeout/interruption, and shutdown explicitly; state that no tracker readback or mutation completed, and base final status only on previously recorded evidence plus bounded local probes.

## Improvement: preserve history without rewriting public destination branches

Condition:

- When splitting tracked paths into existing public repositories whose published histories must remain intact

Action:

- Do filter committed source history in a disposable `.ept/tmp` clone, merge each filtered lineage into destination `main` without squashing, verify old remote tip remains an ancestor, then use dry-run and fast-forward pushes only. Record source-to-filtered commit-map examples, destination merge hashes, and anonymous recursive-clone proof.

## Improvement: recheck mutable public-hosting baselines before QA approval

Condition:

- When reviewing QA cases that embed public repository HEADs, tag/release state, redirects, or GitHub API expectations

Action:

- Do verify current branch and redirect hashes with anonymous `git ls-remote`, count tags from `ls-remote --tags`, and record REST rate-limit failures separately. Don't treat PowerShell `@($null).Count` as an empty GitHub list count; empty REST responses can become `$null` and falsely report one item.

## Improvement: avoid self-referential deployment evidence hashes

Condition:

- When a deployment-audit document records the root commit but committing that evidence will create a new root HEAD

Action:

- Do label the cloned commit as the audit baseline, state that the evidence commit is its docs-only successor, then verify and report the final pushed HEAD separately. Keep destination pins exact and re-run the credential-disabled clone update after push; don't claim the document embeds its own commit hash.

## Improvement: verify published PyPI metadata via core-metadata/provenance, not just the JSON API

Condition:

- When verifying a just-published PyPI release (new version or re-publish) exposes project_urls/license/classifiers/updated long description

Action:

- Do poll both <https://pypi.org/pypi/><pkg>/json AND the release-specific /pypi/<pkg>/<ver>/json, and read the sorted wheel core-metadata from files.pythonhosted.org using the URL scraped from the simple index. The JSON `info` (latest release) lags due to eventual consistency seconds-minutes after upload; the pinned <ver>/json and the .whl.metadata byte stream are authoritative and update first. This task: the JSON `info` still showed 0.1.2/null/[] while the simple index and 0.1.3 core-metadata already proved the fix live; by the next poll info.version=0.1.3 with project_urls/license_expression/classifiers populated.

## Improvement: metadata/long-description changes require a version bump when prod publish uses skip-existing:false

Condition:

- When asked to re-publish the same PyPI version after a pyproject.toml/README metadata change (BUG-SUB for missing project URLs/license/classifiers or stale long description)

Action:

- Do bump to the next patch version (0.1.2 -> 0.1.3) and cite why: a finalized PyPI release cannot re-upload rebuilt binaries (prod step runs skip-existing:false; same-version filenames 400). Confirm the previous version pin evidence (Closed QUESTION-115/116, DEVOPS-026 comments) permits the bump, then push the fix commit + new v* tag. The `[project.scripts]`/interface is unchanged so the patch bump is valid; the publish workflow derives the version from the tag (setuptools-scm tag.strict+tag.prefix=v), so the workflow builds clean 0.1.3 only when the v0.1.3 tag exists.

## Improvement: Test PyPI verify step races its own just-uploaded version; re-run the workflow

Condition:

- When the publish workflow "Verify staged release" step fails with "Could not find a version that satisfies pal_found_cli==X.Y.Z (from versions: ...)" immediately after the Test PyPI upload of a brand-new version

Action:

- Do NOT treat it as a real defect. Test PyPI's simple index is eventually consistent; pip resolves the version seconds after upload misses it. Confirm the version is indexed (test.pypi.org JSON lists the release), then `POST /actions/runs/<id>/rerun` (same run id) and poll — the re-run passes the verify step and reaches the production publish. Production PyPI is untouched by the failed first attempt. (Run 36684065636: first attempt failed at verify; re-run success.)

## Improvement: parse .gh_token password line before building authenticated push URLs

Condition:

- When pushing to GitHub via an x-access-token push URL and the token file holds full GCM output

Action:

- Do extract only the `password=<token>` line with a regex `(?ms)^password=(\S+)` before embedding in the push URL; reading the whole file and using it as the token fails with "credential url cannot be parsed" (the file starts with protocol=/host=/username=/password=). Python helper: regex-extract the password token, set the authenticated remote URL, push main + tag, then restore the original remote URL in a finally block.

## Improvement: approve design-stage QUESTIONs after grounding feasibility in repo surface

Condition:

- When acting as the Lead Developers approval gate for design deliverables (QUESTION addressed to tech-lead on a ba_subtask_design/sa_subtask_design parent), and the approval hinges on "the tool already exposes the commands" or "operation parity"

Action:

- Do verify the repo surface BEFORE posting the approval: `pyproject.toml [project.scripts]` entry-point count and names, and count the CLI operations from the parser builder (datasets=33 across 5 resource clients verified by reading `build_parser()`; ontologies=67). Ground the parity claim (superset/operation counts) in the installed artifact, not the design doc's own table.
- Do advance the approval question New→Open→In Progress→Resolved→Closed in one bounded chain after `workflow transitions question <status>` confirms each hop, then remove the Blocks link (NOT the Question link) to the parent. The parents stay Blocked held by their remaining PO approval QUESTIONs (Q-150/Q-151) which at that point have no Blocks links created yet — expect that asymmetry and report it rather than treating it as a gap.
- Do post the approval comment with evidence (verified entry points, operation counts, install-requirement propagation, DEV-STORY mapping) so the closure is falsifiable, mirroring the "ground backward-compat closure claim" pattern.

## Improvement: verify `--assignee` applied on tracker create; correct silently-defaulted authors post-hoc

Condition:

- When creating implementation sub-tasks (design/development/unittest/codereview/testcase/testexec) via the unified tracker CLI with `--assignee <role>` and `--parent`

Action:

- Do `get` a sample of children after creation and confirm `assignee` persisted. Observed 2026-10-01 FEATURE-011 batch: ALL 15 sub-tasks defaulted to `tech-lead` (the `--author` role) despite explicit `--assignee python-developer/qa-engineer`; the CLI silently ignored the assignee option on create. Fix with `update <id> --assignee <role> --author <role>` before advancing status gates (DEV-038/UNITTEST-038/039/040 → python-developer; TESTCASE/TESTEXEC-038/039/040 → qa-engineer; CODEREVIEW-039/040 → architect). Verify assignee after the fix.

## Improvement: tracker comment+update chains abort with ^C; run one mutation per call

Condition:

- When chaining `comment create` then `update --status` (or two `update` mutations) back-to-back in one terminal call, especially after a long comment body

Action:

- Do run each tracker mutation as its own sync command. Observed twice in the FEATURE-011 batch (DEV-039 plan comment interrupted; DEV-040 time+resolve chain interrupted with ^C before the first mutation). Retry the failed single command rather than re-running the whole chain. Plan: comment → verify exit 0 → update (separate call).

## Improvement: New→In Progress is invalid for implementation sub-tasks

Condition:

- When advancing a `development`/`unittest`/`testcase`/`testexec` sub-task from New

Action:

- Do run `New → Open → In Progress` (New allows only Open/Canceled/Rejected/Duplicated; New→In Progress is ValidationError [2]). `design` type follows the same New→Open→In Progress path. CODEREVIEW differs: New→Open directly (no In Progress; review moves Open→Correction/Corrected→Closed or Open→Closed on approval).

## Improvement: scope doc-only skill tests to the current story during migration

Condition:

- When a DEV sub-task rewrites a repository-wide doc-only assertion while sibling stories still hold launchers/scripts

Action:

- Do scope the assertion to the story's own folders (DEV-039: datasets/ontologies only) so the suite stays green mid-migration; generalize to all namespace skills when the final conversion story (DEV-038) lands. A full-tree assertion fails on sibling launchers and blocks the PR. Also delete `scripts/` dirs with `git rm` (empty dirs vanish from git; no `Remove-Item` needed) and verify with `git status --porcelain`.

## Improvement: escape backticks in PowerShell content writes; verify appended markdown

Condition:

- When appending markdown containing backtick-wrapped identifiers (e.g. `` `pal-found-<ns>` ``) via PowerShell `Add-Content`/`Set-Content` with double-quoted strings

Action:

- Do use single-quoted strings for literal backtick content or escape every backtick; double-quoted PowerShell strings treat `` ` `` as the escape character and silently strip it. Observed: 12 SKILL.md install-requirement blocks lost the backticks around `pal-found-<ns>` (rendered plain `pal-found-aip-agents is provided by...`). Fixed with a follow-up `.Replace()` pass. Verify appended content with `read_file` and a per-skill regex check (escape backticks: `` ` `` in the pattern) before committing.

## Improvement: commit split content-only dev work as multiple commits to avoid partial `git add` abort

Condition:

- When `git add` mixes already-staged deletions (via `git rm`) with new modified files and one pathspec no longer matches

Action:

- Do run `git add <specific paths>` for the modified files separately from the `git rm`-staged deletions, or use `git add -A`; a single `git add <deleted-path> <modified-path>` aborts on the missing deleted pathspec and leaves modified files unstaged (observed: DEV-039 commit captured only deletions; SKILL.md+test landed in a second commit). Check `git show --stat` after commit and commit the remainder if the working tree is not clean.

## Improvement: verify EPIC AT-2 fire when reviewing a story batch that passed through Development

Condition:

- When independently reviewing a DEV-STORY batch that advanced through Development to QA, and the batch claims auto-transitions fired correctly

Action:

- Do check the parent EPIC status separately: `type-info epic` shows AT-2 (first_child_reaches_status on EpicLink dev_story) fires from Open→In Progress, but it does NOT retroactively fire once stories already passed Development and sit in QA. Observed 2026-10-01: EPIC-011 stuck Open while all 3 linked stories (038/039/040) are in QA — the auto-rule missed its window. Report it as a data-integrity issue for Architect/BA to transition manually; do not manufacture the cascade.
- Do AST-count `_add_operation` registrations when a tool CLI does NOT use an OP_SPECS tuple literal (datasets build_parser style = 33 ops from 15 direct + 18 loop-expanded calls); ontologies uses OP_SPECS tuple (67 exact). Verify operation parity claims against the tool-side parser, not the SKILL.md table alone.
- Do count test functions per commit (`git show <c>:` + regex `def test_`) to validate 14/14→16/16 trajectory claims; run the suite at HEAD as the authoritative check.

## Improvement: post closure evidence comment BEFORE Resolved->Closed and set resolution via --field

Condition:

- When closing a dev_story (Resolved -> Closed) per the Resolved instructions ("Set resolution (Done/Canceled)" then "WHEN DoD met THEN move to Closed")

Action:

- Do set resolution first via `update <t> --author <role> --field resolution=Done` (repeatable key=value), then post the acceptance-mapped completion evidence comment, then `update <t> --author <role> --status Closed`. The `update` success line's priority display is unreliable (showed Medium while `get` reports High) - confirm real state with `get`. Remember the story-level Close DoD requires NO active blocker link on the STORY; a CODEREVIEW child showing `Blocked=Yes` from an inbound DEV->CODEREVIEW `Blocks` link (targets the child) is cosmetic and must NOT block closure - confirm via `link list <story>` (Contains + EpicLink only) and proceed.,

## Improvement: FEATURE auto-advances on story close but EPIC In Progress->Resolved can stall - report, don't force

Condition:

- When all a feature's dev_story children close and the request asks whether auto-transition rules advanced FEATURE and EPIC

Action:

- Do verify observed statuses WITHOUT manual transitions: `get FEATURE-011` (Waiting for Implementation -> Resolved fired via AT-1 all_children_reach_status dev_story [Closed,...]) and `get EPIC-011` (still In Progress even when all EpicLink stories are Closed - In Progress->Resolved AT-1 did NOT fire). Confirm the EpicLink sibling set with `link list EPIC-011` (038/039/040 all Closed) to rule out a non-terminal sibling. Report the stall as an observed state for an Architect/BA decision; do NOT manually force the epic transition to manufacture the cascade.

## Improvement: check split-guide targets and versioned selectors

Condition:

- When reviewing generated per-operation SDK guides and manifests

Action:

- Do verify every manifest behavior path contains its exact method heading; check each v1/v2 explanation against that version's source signature, especially branch and transaction selectors. Counted files or passing resource-client fixtures cannot prove a reader can find or call the composed route.
- Do parse exact guide command strings with pinned CLI and SDK, then compare parsed JSON, omitted fields, preview flags and transport trace to approved source. Tests with equivalent hand-written commands do not prove shipped examples work.

## Improvement: separate generated model fidelity from reader meaning

Condition:

- When reviewing generated SDK model/error pages against frozen source

Action:

- Do normalize line endings before comparing source snippets; verify source hashes, AST dependencies, consumers, code fences and local page hashes per symbol. For formal case approval, recompute every cited contract and example SHA-256 from candidate bytes; put any corrected hash in approval evidence so the executor has one exact identity. If purpose text changes an accepted contract hash, preserve old formal rows and require scoped QA retest with supplemental new-hash binding before transferring PASS. Then review reader meaning separately, including docstrings attached after aliases, missing JSON examples and source-silent errors. Don't count structural closure as semantic acceptance.

## Improvement: resolve question closure workflow conflicts before unlinking

Condition:

- When a `question` in Resolved requires a resolution field absent from its configured allowed fields, or its parent requires a terminal blocker before unlinking

Action:

- Do inspect current `get`, `type-info`, transitions, parent instructions and links via CLI; test field validation using synthetic fixtures only. Escalate incompatible instructions to workflow owner and requester; keep blocker and status unchanged until resolved. Don't infer permission to skip an instruction from CLI allowing a direct transition.

## Improvement: distributed-skill doc-only violation hides under examples/ not scripts/

Condition:

- When validating a distributed skill folder for the SA-DES-012 doc-only rule ("no script files"), especially the 18 CLI namespace skills

Action:

- Do check for ANY non-Markdown asset in the folder, not just `scripts/`. A fixture script shipped under `examples/` passes `scripts/*.py` gates. Classify by namespace-skill vs knowledge skill: `pal-found-dev` legitimately ships ~493 example files (including `.py`) under its own FEATURE-013/015 design; the 18 CLI namespace skills must be Markdown only. Reconciliation is (a) express required QA payloads as documented static examples and relocate the executable harness to `tests/fixtures/offline/<ns>/` (mirroring the topic-acceptance runner's approval), not a blind delete. Strengthen the gate to reject `examples/` dirs and executable suffixes anywhere in a namespace skill, then prove it with a reintroduce-then-remove negative probe.

## Improvement: ^C terminal display after a tracker write usually means the write already committed

Condition:

- When a `comment create` or `update --status` call renders `PS ...> ^C` and no exit code, on the shared pwsh terminal

Action:

- Do re-read with `comment list` / `get` before retrying; the write typically completed server-side (this session: the Answer comment and the Open transition both landed despite `^C`). Kill the wedged terminal with a valid id or start a fresh call, then verify state. Do not blind-retry a `comment create` or it duplicates.

## Improvement: separate SDK constructor preview from CLI preview

Condition:
- When approving a preview-query test that creates a real SDK client

Action:
- Do capture CLI-built kwargs as well as the serialized request URL; an SDK client initialized with preview=True can make a wire assertion pass even when the CLI omits preview. Check one query value, all endpoint paths, and parser rejection before client creation.

## Improvement: distinguish operation coverage from package coverage and partial time

Condition:
- When a documentation skill subtask asks whether per-operation fixtures meet coverage DoD and historic contributor hours are unknown

Action:
- Do check the skill design for its own coverage rule before borrowing a numeric threshold from a separate tool package. Require each owned operation and source-derived edge cases to pass; keep independent QA separate. Record only measured work in `time_spent_hours`, with a ticket comment naming the measured interval and unknown earlier work. Don't copy one subtask's measured time into another.

## Improvement: align review tree with venv deps and launcher installs

Condition:

- When reviewing a branch commit that adds a new runtime dependency (e.g. `toon-format==1.2.0`) and running tests at the branch tip

Action:

- Do install the branch-declared dependency into the active venv before judging tests, and run lint (Ruff) and the fix-file's own suite at the tip. Classify console-entry-point/launcher test failures as P3 environment when the failing interpreter is a different install (global `D:/app/Python/Scripts/...exe` vs workspace `.venv`); don't count them as defects. Read the SDK method signatures and `maybe_ignore_preview` before asserting a kwarg reaches the wire.

## Improvement: separate the named fix commit from sibling branch commits

Condition:

- When an isolated branch carries the named fix plus unrelated commits touching shared modules

Action:

- Do confirm the reviewed line is unchanged between the fix commit and branch tip, then scope findings to the fix commit and run the shared-module suites only as a regression check. Report sibling-commit gaps (e.g. a now-dead `_validate_timeout` at tip) as P3 with the branch-tip file evidence, not as defects in the reviewed commit.
`n## Improvement: preserve offline reader evidence beyond temporary workspace`n`nCondition:`n- When reviewing formal QA that cites reader scripts, prompts, host guards, and output only under auto-cleaned temporary paths`n`nAction:`n- Do verify hashes and rerun controls, then require reviewed durable artifact bytes or equivalent full ticket evidence before final acceptance. Record partial verdict and exact remaining gate.`n

## Improvement: separate isolation requirements from provisioned boundary approval

Condition:
- When offline reader isolation relies on an unspecified Windows process boundary

Action:
- Do distinguish approved requirements from proposed enforcement; ask architect and provisioning owner to approve and supply a fail-closed boundary. A staged input list does not isolate a reader while shared workspace QA maps, tracker, and source oracles remain readable. Require paired live positive controls and denied file, network, browser and child probes, plus independent QA oracle separation. Don't treat Python monkeypatches or a disconnected NIC alone as process or loopback isolation.

## Improvement: distinguish question resolution from remaining acceptance gates

Condition:
- When a clarification answers a blocked bug but exposes a separate unresolved QA dependency, or a dependent guide defect waits for that bug to close while bug acceptance requires the guide retest

Action:
- Do record evidence and QA handoff separately, remove only the answered question blocker, restore the documented prior status when required, and tell the bug assignee to manage the remaining dependency. For circular `DependsOn` gates, prove the implementation prerequisite on an exact reviewed commit, then route link correction and dependent retest before root bug closure. Don't claim restoration satisfies acceptance. Stop at Resolved when Closed belongs to the requester.

## Improvement: separate reviewer role from source authority

Condition:
- When owner approves a source reviewer role but reserves source-owner confirmation and execution permissions

Action:
- Do distinguish conditional plan review from exact diff approval, edit authority and execution permission. Keep blockers until confirmed; record independent reviewer identities, disclosure authorization and acceptance evidence separately.

## Improvement: normalize scorer trace without inventing evidence

Condition:
- When formal scorer compares summary oracle with richer reader SDK trace

Action:
- Do map wire fields, runtime types, modes and error fields one by one; bind scored summaries to trace bytes, preserve nulls and full error envelopes, and verify each supported mode result. Keep absent fields as gaps. Group six-dimension decision text by every public branch family and compare distinct fault/state prompts against the staged guide, including unchanged rows after a scoped correction. Check explicit public method/parameter requests, such as raw pagination versus ordinary iteration and streaming chunk size. Map each operation to source release stage; Private Beta requires explicit enablement beyond generic resource grants. Identical recovery across unlike faults, input-validation advice for HTTP conflict, or restore advice for website deployment is a semantic hold even when headings, lengths and trace hashes pass. Require exact-SHA scorer review, negative controls and full rubric before PASS.


## Improvement: test Literal collisions when reviewing AST closure

Condition:
- When a source-inventory parser treats annotation strings as forward references

Action:
- Do test Literal values equal to existing model/error names, not only missing names. Scan frozen SDK for non-self collisions and compare dependency graph with independent oracle. A generic string pass before Literal filtering creates false edges.


## Improvement: score uncertain writes by correct decision

Condition:
- When synthetic readback differs from requested mutation and approved case tests uncertain-write recovery

Action:
- Do treat mismatch as unresolved evidence, verify bounded exact-identity readback, stop and no replay. Do not require matching version for a correct adverse-branch decision; keep concrete annex shape and semantic review separate.


## Improvement: verify branch and engine semantics at the cited operation

Condition:
- When a QA oracle labels an interactive write as sandbox-only or gives one version floor for several transform decorators

Action:
- Do check the official operation-level documentation for actual transaction effects and each decorator minimum. For frozen source batches, hash each snapshot, read the article body at its claimed URL, compare all six claims with exact current page headings, and label synthetic values, local policy and unobserved access separately from platform behavior. For APPEND recovery, separate file overwrite rules from logical-row deduplication and a failed job from previously completed jobs that may have written. Preserve prior verdicts; source binding alone does not grant reader or full case approval.
- When QA adopts a reviewed source batch into expected JSON, compare exact predecessor and successor objects; allow only named topic source-review fields, preserve historical pending state, match every dimension URL/heading/hash to frozen manifest and candidate page bytes, then rerun focused cases.
- When reviewing atomic claim fixtures, split assertions with separately falsifiable conditions or outcomes. Bind synthetic values and diagnostics to frozen prompts plus reproduced local probe evidence; bind package-export claims to exact package bytes. Don't assign official-page URLs to observations those pages cannot substantiate.
- When reusing historical source or REST/model audit PASS, do map each current claim to prior reviewer, verdict scope, pinned source bytes/hash, version and identical current page/section hash. Re-read named local heading for the full assertion even when official source supports it; a matching page hash can preserve a missing local prerequisite or recovery step. Retained official snapshots suffice only for unchanged reviewed claims; local anchor maps and formal case IDs alone do not promote whole-page meaning. Review changed model pages and composite/negative guide claims separately. If owner forbids byte retention, treat manifest plus transient two-person review as drift evidence only until BA/SA acceptance design and owner approval explicitly authorize its weaker replay contract.
- When reviewing manifest-only source retrieval, do bind effective request headers including Accept-Encoding and cache conditions, response Vary and redirect chain, and a full-body response. A 304 or missing body cannot prove a matching byte hash. Before final candidate freeze, label two-person review preliminary and bind exact claim/page/candidate SHA; at final freeze, recheck unchanged claim/page and use fresh unconditional same-hash, same-version retrieval before scoped carry-forward. Changed source or local bytes need fresh two-person claim review; keep inaccessible source pending.


## Improvement: require concrete adverse validator evidence

Condition:
- When QA rephrases an unsupported-platform claim as a fixture-specific rejection

Action:
- Do verify the fixture contains the exact validator diagnostic or a reproducible validator path. For mutation controls, pass staged bytes through the actual comparator, require a specific finding beyond a hash mismatch, rerun positive and negative cases, and check `python -O` cannot bypass assertion gates. A promise that a tool will reject input is not executable evidence.

## Improvement: isolate long-path skills integration

Condition:
- When creating a Windows worktree for a large skills tree with deep generated paths

Action:
- Do enable Git `core.longpaths` for checkout, choose short path under `.ept/tmp`, and verify worktree registration. Before freezing, list Closed defects in owning stories and compare their reviewed page blobs with candidate; include followup audit metadata commits. For a whole reviewed branch, preflight `git merge-tree --write-tree`, merge without squash, and compare the result against both parents to prove reviewed blobs and main-only fixes survived. For selected commits, check parent and cherry-pick with `-x`; verify resulting blobs against reviewed sources. Compare distributed-skill and QA-fixture tree IDs against base. Keep provisional chains separate. Run exact CI lint target, focused tests and formal candidate hash guards with `--basetemp` at absolute parent `.ept/tmp`; archived evidence can make blanket diff/lint checks noisy. Preserve historical PASS rows when page hashes change; record exact stale asset counts, REST bundle digest and remaining gates instead of weakening the guard.

## Improvement: validate public annex fixture meaning beyond hashes

Condition:
- When reviewing generated reader-visible annex packets or binary-response guidance built from frozen SDK operations

Action:
- Do check typed response payloads against each SDK model, branch labels against decoded byte lengths, sync versus async cancellation, input/result mapping cardinality, and write/readback order. Scan new templates for inherited private oracle fingerprints; enforce method-free discovery in a separate first disclosure. Passing file hashes and leak-key checks do not establish executable semantics.
- Do compare every exact literal in semantic fallback with public output codes; test a semantically equivalent alternate label when only `string` is disclosed. Put fail-closed unresolved cases before any authored-object equality fast path. For released cases, run completeness checks even when input equals authored evidence; test authored evidence against public scope. Check path fragments against real headings rather than nonempty `#` text.
- Do inspect SDK response mode before accepting a byte-cap claim: ordinary decoded and RAW modes may buffer whole response before caller access. Require explicit STREAMING context, chunk-count limit and closure for bounded download; reflect mode distinction in reader prose.


## Improvement: require complete QA field sets in source-bound case guards

Condition:
- When a verifier compares selected QA operation decisions with a source oracle

Action:
- Do reject omitted modes and undisclosed journey fields explicitly. Probe partial method/resource leaks in both namespace and journey prompts; exact full-ID screening alone misses them.
- When reviewing navigation and URL-audit guards, do pair valid nested `../` return route with broken sibling route; delete reviewer, reason, and disposition one at a time. Call real guard functions on isolated fixtures so each omission must fail.

## Improvement: check audited page hashes after a narrow documentation fix

Condition:
- When source-reviewed skill pages change or QA packet comes from another branch while an offline audit stores exact page hashes

Action:
- Do verify ancestry and QA packet presence at target commit, compare all topic and audit page hashes plus exact URL path/line/address sets against maintainer register, and recompute PASS/UNCERTAIN counts from current verdicts. Hash frozen expected bytes at the named packet commit; a mutable successor can retain the same inventory while changing verdicts. Reconcile parent deliverable counts. Check review status prose against current binding so old "pending integration" claims do not survive integration. Report stale rows, absent packet files and count drift. Keep inventory equality separate from per-file meaning, URL disposition and reader scoring; don't approve whole audit until packet, ledger and QA retest bind one commit.
- Do rerun full path-hash rebind after narrow guide cherry-pick, compare changed path set with Git diff and reviewed ancestor blobs, and keep historical semantic verdicts frozen. For QA-only successor, bind `candidate_commit` to reviewed skill parent and verify only named digest fields changed. Bound byte continuity does not grant reader or full case approval.
- Do check both `maintainer/offline-knowledge-audit.json` and QA `expected.json#audit_inventory` against merged guide bytes; a QA-only branch can preserve stale hashes from before a reviewed guide fix, even when its own blobs and merge ancestry are exact.
- Do identify each failing audit file's owner and actual generator before assigning a fix. Keep maintainer audit metadata with its story owner and QA expected decisions with QA. When guide bytes change, bind current hash and line count, demote current accepted/PASS claims to pending/UNCERTAIN, and preserve old review only under its historical page hash until fresh QA.
- Do verify each current audit `review_evidence.candidate` contains its recorded `page_sha256`; a parent SHA paired with a child-only page hash is invalid provenance even when current file hash, line count and URL anchors match. Keep parent review under historical hash.

## Improvement: join exact operation sets before accepting route counts

Condition:
- When route audit totals match formal acceptance totals or a fix changes shared behavior pages

Action:
- Do join exact operation IDs with accepted manifests and owner partitions; split heading forms by ID. Count every accepted operation sharing each changed page, then require scoped hash-bound QA for all affected rows. Don't infer set equality from matching totals.

## Improvement: verify restored tests against reviewed blob

Condition:
- When an integrated candidate drops a reviewed regression test

Action:
- Do compare restored bytes and blob to reviewed commit, inspect whole correction diff for scope drift, then run focused suite on exact corrected worktree. Keep fixture results separate from independent reader acceptance.

## Improvement: audit universal permission claims against every command

Condition:
- When standalone skill prose says all commands require access to a named target resource

Action:
- Do inspect pinned SDK and CLI signatures for target-free operations, creation calls, and token-user settings. Scope access text by operation; test a claimed resource requirement against every documented command before approving.

## Improvement: prove release wrapper and verifier together

Condition:
- When a release gate starts calling an evidence verifier through a subprocess

Action:
- Do check committed verifier and input blobs against exact HEAD, inspect timeout and nonzero handling, then test a changed accepted asset through the release CLI. A unit test that stubs the call plus a direct verifier test does not prove the combined command path.

## Improvement: compare regenerated pages and review metadata separately

Condition:
- When reviewing deterministic generation of source-backed pages with human review records

Action:
- Do compare two seeded output trees byte-for-byte against each other and reviewed candidate pages. Compare registers by exact IDs and fields; permit only explicit review-status resets to pending. Do not treat reproducible output as semantic approval or erase reviewed candidate dispositions.
- Do record both raw hashes, prove normalized text equality, and bind QA to committed bytes when Windows newline conversion changes generated bytes. Don't call a normalized match byte-identical.
- Do reset aggregate closure and local-meaning status whenever a changed symbol returns to unreviewed; run focused catalogue tests after combining independently reviewed page fixes to catch stale page and prose hashes.

## Improvement: distinguish archived controls from current runners

Condition:
- When QA cases cite committed control scripts preserved from temporary review work

Action:
- Do resolve script paths from committed location before approving execution cases. If inputs are absent or stage writes would touch archive, require separate `.ept/tmp` runner bound to exact current candidate, pinned source and named findings. Check reviewer identity and source hashes separately when archive verifier omits them.
- Do rerun staged positive and malformed controls against clean candidate; require each malformed control to produce its named semantic finding, beyond hash drift or a stored verdict. Verify current page hashes, installed source hashes, reviewer identities and archived artifact bytes with separate exact checks.

## Improvement: prove staged verifier actually runs

Condition:
- When a fixture runner accepts scripts by main-block syntax and printed success

Action:
- Do test an unreachable verifier call plus fake PASS and a caught verifier failure plus fake PASS. Require direct successful verifier invocation under dispatch denial; AST call presence and nonempty stdout alone prove no execution.

## Improvement: route generated-file defects to source owner

Condition:
- When QA finds defect in generated page under domain story but indexed handoff assigns page and generator to core story

Action:
- Do inspect generator source and approved file ownership before authorizing edit. Keep domain QA defect for acceptance, route durable generator plus page correction through linked core remediation or documented delegation, then require independent current-page retest. Don't accept page-only patch that regeneration overwrites.

## Improvement: separate Python omission from downstream defaults

Condition:
- When reviewing generated SDK model prose about optional configuration defaults

Action:
- Do inspect pinned field defaults and serialization, then distinguish omitted wire fields from documented downstream client defaults. Probe `to_dict()` with fields unset; describe numeric values as documented behavior for pinned source, not guaranteed deployed connector settings. Keep field table and source quote unchanged, and require fresh QA hash binding after prose changes.

## Improvement: bind archived QA rows to frozen inputs

Condition:
- When reviewing durable copy of partitioned QA results from temporary files

Action:
- Do compare exact committed path set and every blob with frozen originals. Bind each replay log, exit record, control and answer to case, candidate, reader and reviewed source bytes; recompute verdict counts and reviewer identities. Check source locator coverage. State archive candidate and replay limits; URL/hash locators without source bytes do not prove offline source replay or current candidate acceptance. Check archive commit ancestry and remote readback separately from local byte integrity.
- Do inventory actual retained logs before writing archive plan. If original stdout/stderr absent, replay exact frozen host and reader under reviewed guard, retain new logs with timestamp and hash, then seek independent review; don't describe missing old logs as preserved bytes.

## Improvement: compare private SDK adapter contract beyond minimal wire cases

Condition:
- When reviewing a confined `RequestInfo` adapter that replaces one generated SDK call

Action:
- Do compare every SDK path, query, header, body, timeout and response field against adapter; test omitted required body fields directly at adapter boundary. A parser-required field can still be absent in the adapter, and accepted trace fields can disappear when `header_params` is hand-written.

## Improvement: rebind staged readers after candidate drift

Condition:
- When frozen reader packet binds older skill tree and current candidate changes guide bytes
- When reviewing frozen reader retest in multi-branch skills repository

Action:
- Do compare exact tracked path sets and staged bytes against candidate Git blobs, not inventory hashes alone. Match every private row source/guide/contract/example hash and operation ID to approved partitions; scan public prompts for method leaks. Require fresh reader answer for changed citations and observed controls in actual reader runtime before scoring. Keep old answer historical.
- Do verify tested commit ancestry and guide hash on its own branch; don't infer candidate drift from default checkout HEAD. Mark protected-branch promotion and later candidate continuity separately.

## Improvement: review Windows async guard paths

Condition:
- When same-process network guard blocks Windows asyncio loop self-pipe during frozen reader fixture

Action:
- Do replay exact frozen call under guard before approving workaround; `asyncio.run()` creates fresh Windows loop, so precreating another loop alone cannot fix self-pipe denial. If host supplies trusted loop route, bind it narrowly to fixture and deny loop `create_connection` and `sock_connect`; test numeric public and loopback async paths plus socketpair under guard. Keep original failed result and runner hashes. Do not equate Python monkeypatch denial with OS isolation or score an unprompted API version.
- Do compare all bound flow files against prior manifest, run fresh A06 and A07 host replays, and probe direct socketpair plus external/DNS/HTTP/private/child denial. Count frozen reader files separately from submission metadata.

## Improvement: distinguish SSE fixture framing from guide defects

Condition:
- When frozen reader SSE assertion receives no events while public guide supplies a working fixture

Action:
- Do compare emitted frame bytes with staged fixture delimiter, bind exact answer and result hashes, and attribute literal backslash-n framing to reader code when public example emits LF LF. Keep failed answer frozen; allow symptom plus public example in retry feedback without private method or expected result. Score method identity only when public prompt specifies it.

## Improvement: map reader facts to frozen topic leaves

Condition:
- When a blind reader groups several topic answers under different JSON labels than frozen six-dimension rubric

Action:
- Do score each fact under owning guide leaf, then check every dimension against frozen matrix and its source heading. Keep synthetic journey decisions separate from per-topic completeness; verify frozen answer hash and timing before opening private oracle.

## Improvement: count caught guard violations in fixture runners

Condition:
- When reviewing same-process offline guards with reader-controlled code and per-run budgets

Action:
- Do record denied attempts inside guard, separate canaries from reader attempts, and fail even when reader catches denial. Check deadline after reader returns, distinguish received from retained streamed bytes, and require exact zero-request outcome types.
- Do allow one received byte beyond a streamed cap only when exact fixture expects cap detection, retained bytes stay within cap, outcome says cap exceeded, and selected response/client close. Check other runs for unplanned budget excess.

## Improvement: separate auth construction from behavior

Condition:
- When QA probe constructs SDK auth objects and claims full authentication behavior

Action:
- Do check token acquisition, failed refresh, supported sign-in state creation and non-auth input rejection separately. Count constructor-only evidence as scoped; private state injection proves comparison order only.

## Improvement: review SDK exception import surface

Condition:
- When reader correction catches SDK-wrapped transport errors

Action:
- Do verify exact exception classes against observed traces and pinned SDK public exports. Reject `_errors` imports when package root exports same classes; hash corrected source before fixture replay.


## Improvement: bind reader PASS to executed authored assertions

Condition:
- When QA runner reports PASS plus request totals for frozen reader code

Action:
- Do hash frozen answer, task, runner and report; inspect runner calls and each authored assertion path. Match observed fake requests, denials, closures and citations to frozen case branches. Keep scoped case verdict, guide semantic rows and whole ticket DoD separate.


## Improvement: deny runtime writes to hash-bound reader helpers

Condition:
- When reviewing offline reader hosts that admit a hash-bound shared helper

Action:
- Do test reader-time writes to helper, input and submission after startup hash validation in both native and annex paths. Reject write modes and `os.open` write flags even for allowlisted paths; wrong-SHA startup controls alone do not prove immutability. Check direct `_io.FileIO` and native process bypasses, count each canary from observed denial, and use explicit failure checks. If imported reader or fixture code uses `assert`, reject `sys.flags.optimize > 0` before replay. Disable bytecode writes before guarded imports, then check exact input path set and hashes after replay.
- When passing a checked `Path` into C `_io.open_code` on Windows, do convert to `str` after the allowlist check; C API rejects `WindowsPath` before reader output. Preserve failed stage and use a new destination for retry.


## Improvement: treat public ordered request as executable input

Condition:
- When reader-visible branch supplies sample_element plus body_length and a distinct ordered request body

Action:
- Do compare reader constructor with ordered_event body and trace digest before classifying SDKInternalError. Preserve frozen failure, version reader fix, target failed branches, then rerun uniform inventory under new source SHA before full semantic PASS.

## Improvement: pin replay identity across full batch

Condition:
- When reviewing versioned reader correction and uniform trace replay

Action:
- Do match targeted keys to every defect branch, bind exact interpreter path and SHA, and require every trace code SHA equal approved reader SHA. Derive and compare full key inventories from frozen public stage and approved aggregate; check fresh output dirs and negative controls. Fail batch on mid-run reader or runner drift; separate packet review from observed replay.
- When approving public observations from replay, do rehash every trace against both batch and aggregate, compare every disclosed row field with its bound trace and prior reviewed field whitelist, and check guard canaries against runner source. State when iterator arguments or denial events come from code binding rather than direct trace fields.
- When feedback corrects reader closure fields, do join every disclosed mode to frozen answer and approved public row by exact operation ID, mode and null fault; check selected client flag plus all response flags before host cleanup. Ignore nonselected client flag. Bind prior answer and packet hashes, same reader identity, new output path and original FAIL; approve disclosure only. Strip assessor/QA workflow status fields from reader-visible packet; bind versioned output destination outside frozen submission directory.

## Improvement: keep ZIP semantic match separate from raw byte gate

Condition:
- When replayed ZIP body hash drifts because archive entry timestamps change

Action:
- Do retain raw hashes and byte-identity FAIL. Verify exact member names/order, uncompressed content hashes, all other ZIP metadata and request/result fields; require actual or independently reconstructed bytes to prove timestamp-only drift before a separate semantic verdict. Keep diagnostic path/stack logs QA-only and redact before reader disclosure.
- When QA replays frozen reader code, do distinguish the new QA runtime controls from the original reader identity/session. Reused constants and identical rows do not retroactively prove original-runtime guards or a new independent reader submission.

## Improvement: disable optional plugin scans at source

Condition:
- When offline reader guard catches host distribution metadata read from Pydantic plugin discovery

Action:
- Do inspect exact installed Pydantic loader and version, count host plugin entry points before guarded reader phase, then set `PYDANTIC_DISABLE_PLUGINS=__all__` before Pydantic imports only if plugin count is zero. Keep file deny and zero-attempt gate; bind loader hash and inventory to new replay. Don't count caught metadata read as PASS or widen allowlist.

## Improvement: compare runtime subtype with declared SDK return

Condition:
- When offline assessor rejects result_type string despite valid request and decoded result

Action:
- Do inspect installed SDK return inheritance and public contract. Accept valid subtype when contract names base type; keep actual runtime type in evidence. Classify exact-name mismatch as comparator defect before asking reader to change code.

## Improvement: count citation failures by row and dimension

Condition:
- When frozen reader report flags local guide heading citations across many annex branches

Action:
- Do hash frozen answer, scorer, report, and staged page; compare cited heading with exact staged heading. Count unique failed rows and per-dimension failures separately, since one branch may fail two dimensions. Check scorer uses exact heading and public task asks for concrete local citations before assigning reader versus guide fault. Keep mechanical verdict separate from semantic approval.
- When public schema asks for a heading title but private rubric requires `path#heading`, count exact title matches on each hash-bound staged page and candidate suffix matches separately. Version rubric for valid page headings; never silently replace a different reader heading with a private candidate. Keep genuinely absent headings as reader failures.
- When one citation field carries several path-qualified pages and headings, do parse each page/heading pair in order and verify every exact heading on its own staged page. Compare public format contract with private parser grammar before assigning reader fault; preserve original mechanical FAIL and version scorer when valid multi-page citations were rejected.

## Improvement: review reader metadata rebinding as whole flow

Condition:
- When collector changes accepted blind-reader metadata after public prompt revision

Action:
- Do diff entire flow against last approved version, hash all bound files and reader inventory, then test wrong metadata, extra/changed/missing files, identity, version, prior hash, prompt hash and UTC. Re-run prior comparator controls and preflight; approve only exact candidate bytes, with actual guarded collect and semantic score still pending.
- Do verify named original reader remains addressable before feedback handoff. Completed agents may be absent from live inventory; use durable same-identity readback plus manager reactivation before disclosure. Mark packet content PASS separately from pending dispatch. If identity cannot be resumed with provenance, rebind fresh isolated identity and rehash packet.
- When feedback packet names new output root, do require exact allowed changed files plus copy/preserve inventory for frozen prior submissions and paired helpers. Check every action against public prompt; don't cite field definition when public schema only names field.

## Improvement: audit directory reads and denial provenance

Condition:
- When reader host claims private-file isolation or scores denied-access probes

Action:
- Do inspect audit events for directory listing and file opens, including outside-workspace paths; test existing private targets and allowed public roots. Require host-recorded denial event per scored probe. Don't accept broad-caught exceptions, missing targets, or reader booleans alone as guard proof. Compare public surface schema with comparator labels; normalize semantic aliases or publish literal codes before scoring.
- Do bind reader ID, sealed packet hash, output path and assigned owning folder to independent host policy before dispatch. Prove public search/browser/HTTP/DNS, child-process network, and existing sibling/private open/list denial with host-side logs; prove owning-file and declared fixture-tool access under same policy. Candidate Python guard probes prove fixture process only.

## Improvement: verify retained request ID values in reader evidence

Condition:
- When offline reader guide says retain request IDs after uncertain writes and fixture supplies `x-request-id`

Action:
- Do inspect response capture and answer records for literal observed ID values. Header construction or prose naming request ID alone fails retention. For transport exceptions with no response, require explicit absence; don't invent ID. Keep request ID distinct from idempotency key and target RID.


## Improvement: keep versioned heading scoring structural until human review

Condition:
- When a versioned rubric accepts public short headings on hash-bound staged pages

Action:
- Do check unique exact heading and page hash, answer and observation bindings, adverse citation controls, and preserved old flow. When host promises heading citations, reject path-only citations and empty anchors before heading lookup; test this negative path against full host. Exercise every public citation delimiter, including comma plus H2, and reject any unrecognized Markdown page token before semantic review. Keep citation-free public text pending. Require reviewer quote plus semantic basis and ticket identity for each PASS; keep unreviewed dimensions pending and formal acceptance false. Keep truly absent headings failed and frozen reader failure historical.

## Improvement: run every public case before packet approval

Condition:
- When pre-reviewing blind-reader packet with runnable fixtures

Action:
- Do execute every full public command with neutral probe in isolated copy. Inspect fixture status and returned case body, distinct positive and negative observations, guard counters and JSON output files. Packet hashes plus one preflight can miss copied controls for wrong case.

## Improvement: reconcile every private annex clause with public field rules

Condition:
- When scoring blind-reader annex dimensions from private rubric and public JSON schema

Action:
- Do compare every private pass and fail clause with exact public task, given state, output field rules and runnable input before verdict. When one hidden condition appears, scan all dimensions in that case for the same condition before counting failures. If private clause adds unprompted values, branches, cardinality or method syntax, keep dimension pending rubric correction; don't fault reader for it. Check scorer code for blanket per-dimension verdict sets and generic reasons across unlike operations; require per-case evidence. If public field defines a different collection (e.g. contract/model paths versus resource guides), preserve original score and issue versioned review with exact changed dimension IDs and hashes. Keep independent reader defects separate from QA rubric defects.

## Improvement: run adverse reader code, not only rubric toy controls

Condition:
- When QA promotes a blind-reader semantic recovery verdict using synthetic scorer or rubric controls

Action:
- Do inspect bound reader code and run scoped adverse case in isolated copy of frozen public stage before changing verdict. Hash changed input and bind actual reader output. For missing-file claims, first check whether every candidate has incoming links; a missing linked file may already be reported through broken-link detection. Do not invent an unlinked variant absent public fixture or expected inventory. Keep rubric-level positives separate from executable negative behavior and full structural G1.

## Improvement: separate stream offset from next record

Condition:
- When reviewing manual subscriber commits with sparse record offsets

Action:
- Do distinguish last processed commit, server next-read position and next actual record offset. Derive position from public protocol rule; require observed readback for server-state claim, or label position conditional when readback absent.

## Improvement: isolate annex shape rejection without changing evidence

Condition:
- When guarded annex collect returns successful reader payload but comparator marks technical FAIL

Action:
- Do compare observed keys with frozen public return schema and trace exact comparator assertion. Run read-only projection of immutable payload through same comparator to isolate extra-key failure; keep original technical FAIL and require versioned reader output or approved public schema change before rescore.
- Do verify proposed public-schema builders actually changed hash-bound reader prompt. A helper file with nested fields does not authorize comparator demands when frozen prompt still declares top-level keys only. For path inventories, compare intended path classes with comparator predicate; broad segment matching can pull Python examples and guide pages into definition leaves.

## Improvement: bind every private row before scorer handoff

Condition:
- When a corrected guarded collect passes technical probes and QA prepares a private semantic packet

Action:
- Do rehash flow, gate, stage, submissions and every trace; compare trace bytes to prior frozen run, and check runtime has exact task/observation inventory. Rebind every case/code/answer/page/explanation and reviewed rubric change; assert all new dimension review statuses and verdicts pending and old FAIL artifacts preserved before independent scorer receives packet. Inspect optional inherited structural fields by case, since annex rows may omit them and native rows may retain a parser HOLD. Keep reader link-count claims separate from independent G1 graph audit.

## Improvement: separate dimension heading from evidence headings

Condition:
- When public answer schema requires one exact local_heading but evidence is free-text and cites same-page prose or another H2

Action:
- Do verify local_heading independently against unique bound-page H2. Do accept safe bound page citations with prose or other exact on-page H2; keep content semantic PENDING. Do not equate every evidence H2 with local_heading or treat every prose colon as H2 syntax. Reject unsafe or wrong-page paths and explicit bogus H2 claims.
- Do test explicit `## Wrong H2` claims under every accepted delimiter, including legacy `.md:`. A parser can validate em dash and comma H2 labels yet silently accept a bogus H2 after colon as prose.

## Improvement: classify POST batch lookups by effect

Condition:
- When reviewing recovery prose for SDK batch operations using POST

Action:
- Do read SDK purpose/result and staged contract before calling operation mutation. `get_batch` and `get_by_path_batch` POST lookup bodies but do not write. For transport uncertainty, describe unknown read response and bounded authorized read retry; do not claim uncertain write or require write-state readback.


## Improvement: scope source-read proof to observable access

Condition:
- When blind reader host logs guide reads and validates citations

Action:
- Do inspect reader handling of returned guide text. If reader discards it, count logged byte reads and existing headings as access proof only; judge substantive answer separately against frozen oracle, and don't claim causal use of guide prose.
- When a host validates exact guide excerpts but accepts arbitrary decision text, do replay frozen reader against one private changed rule at a time; compare excerpt, attributed decision and concrete action. If changed rule conflicts with unchanged guides, accept retained safe action only with explicit cited conflict resolution; reject claims that changed passage still says opposite. Don't count QA probe scripted to switch phrase as proof about later reader. Keep unaffected conditional branches stable.

## Improvement: keep collect runtime and output empty after host controls

Condition:
- When reviewing versioned reader host before one-shot QA collect

Action:
- Do inspect runtime directory and collect output after targeted controls and before approval. If collect calls `mkdir(exist_ok=False)`, use separate control root and assert native and annex controls write only there. Test occupied-root and competing-output rejection; preserve old evidence and rehash flow before QA handoff.
- Do compare versioned flow file hashes and submission inventories with prior version, run only pre-import/gate checks under `python -B`, then recheck empty runtime/output. Record exact QA input hashes; keep host approval separate from guarded and semantic verdicts.

## Improvement: clear staged helper cache between examples

Condition:
- When one process executes multiple copied Python examples from staged skill

Action:
- Do evict declared local helpers from `sys.modules` after each example, then restore prior modules at end. Test first example mutates helper state and second observes original state; run ordinary examples plus `python -O` import rejection when assertions enforce guard.

## Improvement: keep staged skill inventory exact after example controls

Condition:
- When public packet runs bundled Python example during preflight

Action:
- Do use `python -B` and recheck all staged paths against frozen inventory after controls; imported example can create `__pycache__` outside manifest. After local tests, prefer a separate Git-archive snapshot from exact reviewed commit. Bind commit, top tree, skill subtree, 4376 or current file count, path-set equality, every file SHA-256 and manifest SHA-256. Hold reader dispatch on any extra path; never supply a contaminated checkout.
- Do map staged relative paths to exact Git subtree prefix before blob comparison; unprefixed `ls-tree` keys falsely mark every byte mismatched. Check Git subtree path set both ways, then rehash stage after synthetic examples.

## Improvement: distinguish historical URL scan hash from current line bindings

Condition:
- When a skill audit updates current URL line rows but retains an older aggregate source-tree digest and scan time

Action:
- Do inspect commit history and declared hash scope before calling the digest stale. Verify each changed URL, line and context against current page bytes; record old tree digest as historical scan provenance and require full-tree reconciliation at release audit. Do not revert current line bindings to historical positions.

## Improvement: separate current-host approval from reader tool isolation

Condition:
- When owner approves current host for blind-reader acceptance and process guard passes, but agent tool access remains unproven

Action:
- Do verify exact current BA/SA/QA method before reader dispatch. Treat DNS/socket/HTTP fixture probes as process proof only. Under WORK-019 role-neutral method, score semantic task from frozen answer and independent review; optional outer activity absence neither fails task nor proves non-use. If formal verifier still demands outer-reader denial PASS, version schema and require reviewed contract before promoting evidence.
- When reviewing versioned formal evidence schema, do require exact artifact path and SHA pairs for public packet, task, answer, score, technical logs, and any claimed host implementation, policy and per-case allowlist. Check score's six decisions and evidence against semantic dimensions, citations' local path shape, and rejection of obsolete schema fields. Reject reused case allowlists, temp-only host inputs and hidden oracle in published score. Rebind exact review after each schema revision.
- When evidence artifact embeds candidate commit ID, do make candidate frozen pre-evidence ancestor and resolve artifact hashes at later evidence revision. Compare complete supplied skill Git tree and Git-bound inventory across both commits; refreeze reader packet after any changed skill byte.
- When approved residual-limit method requires observed outer-tool use, do bind trusted per-session inventory and native records for every available shell/exec, web/search, browser, MCP/connector and other channel before packet freeze or reader dispatch. Require trusted unavailable-channel evidence, separate process canaries, and independent post-session inventory/record review; design approval alone never counts as reader PASS.
- Do separate owner choice of amendment route from approval of exact replacement contract; cite both comments before describing decision status in QA matrix. Compare exact prompt prohibitions and disclosed/observed failure predicates across BA, SA and QA; shared residual labels alone do not prove matched acceptance.

## Improvement: count asset drift by exact operation rows

Condition:
- When release gate reports many accepted asset-hash failures after shared REST page edits

Action:
- Do compare ledger-bound and candidate Git blobs per page, then count failed register rows and distinct operation IDs by page. Check register semantic/QA status, historical changed-page packet, and domain QA staged page hashes separately before opening QA work. Reuse matching observed rows; version old-stage packets for changed-page reader checks. Keep content-correction intent separate from source-led acceptance and ledger rebind.

## Improvement: audit semantic report deltas against frozen inputs

Condition:
- When scorer revises verdicts while reader submissions and guarded observations stay frozen

Action:
- Do rehash old/new reports, submitted code/answer, case page, probe and row source. Compare verdicts by unique case/dimension key. Read actual guarded outcome for every PASS_SCOPED native input/result and success row, plus every changed FAIL reason; reject reasons that repeat illustrative answer values as observed output. Map each scoring demand to published task, given, output schema, or linked local guidance. Reject blanket error-cardinality, parameter, or later-effect demands absent that contract. Apply same selected-call versus complete-task scope across cases. Treat source-ID coverage as scoped identity proof; keep field meaning and later effects separate. Check scorer controls execute positive/adverse predicates on cloned public clauses, selected inputs and observed outcomes; label manual pair comparisons separately. Predicate checks do not prove reader execution or recompute all verdicts. Hard-coded matrix contrasts or declared PASS rows prove nothing.


## Improvement: normalize public packet paths on Windows

Condition:
- When public packet inventory validation uses `PurePosixPath` but files resolve through Windows `Path`

Action:
- Do reject backslashes before joining paths. Test `task/..\private.json` as adverse input; fixed packet inventory alone cannot prove validator resists future crafted paths.
## Improvement: count pending semantic rows by case before comment

Condition:
- When versioned private score reports aggregate native/annex PASS, FAIL, PENDING totals

Action:
- Do enumerate each pending case and dimension from exact frozen report before writing defect comments; aggregate annex totals can span multiple cases. Read back comment and correct in place if row attribution differs.

## Improvement: separate evolving-candidate failure from guard defect

Condition:
- When release regression clones current candidate and asserts a clean formal-evidence baseline while accepted asset hashes already drift

Action:
- Do run historical accepted revision and current candidate separately, record each exit and first mismatch, then trace test-file ownership through Git and tracker. Treat current failure as pending evidence until QA decides whether immutable known-clean baseline is required. Don't assign release-test repair to adapter or guard-test owners or deselect final suite.

## Improvement: review count-based reader claims through bound execution

Condition:
- When private assessor treats reader file count plus AST shape as traversal evidence

Action:
- Do bind exact reader code hash and guarded trace, compare full staged relative path/SHA map with frozen manifest, and replay missing, extra, changed, partial, stub and broken-link controls in isolated copy. Label AST check valid only for reviewed code revision; leave QA semantic verdict separate.
## Improvement: scope lint exceptions to frozen evidence files

Condition:
- When archived reader output uses host-provided names and lint fails after evidence publication

Action:
- Do match exact archived paths with per-file, per-rule ignores. Run CI lint command, then stdin-filename controls for unrelated, adjacent, and excluded paths; verify other rules still fail on excluded paths. Compare archived blobs and manifest with parent commit before approval.

## Improvement: review removed assertions in scoped test fixes

Condition:
- When a test-only fix relaxes exact expectations to permit a later adjacent change

Action:
- Do diff every removed assertion against current approved behavior. Keep present safety or uncertainty guards until replacement design is adopted; narrow only the coupling that blocks adjacent work. Rerun focused tests on the corrected commit and supersede any premature PASS.

## Improvement: map supplemental cases to frozen rubric

Condition:
- When QA adds a scoped case in comments without changing frozen prompt and expected files

Action:
- Do compare proposed scoring labels with exact frozen dimension keys. Require a decision for every dimension, with source and candidate bindings recorded as separate evidence prerequisites. Keep case design review distinct from reader execution and whole-ticket approval.

## Improvement: integrate sibling QA fixtures with reviewed harness

Condition:
- When integration base has older QA fixtures than reviewed sibling harness/guard blobs

Action:
- Do compare per-path Git blobs and fixture lineage before selective restore. Stage latest reviewed QA prompts/expected with owned harness paths, then run focused guards. If guard fails on missing schema, trace exact QA fixture successor; preserve source oracles and pending verdicts. Record known acceptance failures separately from integration defects.

## Improvement: triage CRLF warnings without changing reviewed fixtures

Condition:
- When full-range `git diff --check` flags every line of newly integrated, reviewed CRLF fixture

Action:
- Do compare Git blob to reviewed source, inspect `git ls-files --eol`, rerun same range with `core.whitespace=cr-at-eol`, and isolate introducing commit. Preserve exact fixture bytes unless default check is required; then assign normalization, focused retest, and independent rereview before freeze.

## Improvement: reconcile sealed HOLD with final dispatch authorization

Condition:
- When a reader packet embeds `reader_dispatch_allowed=false` and a later gate may authorize dispatch

Action:
- Do bind predecessor and successor gate hashes and define exact authority: either review a final gate that explicitly supersedes packet HOLD for approved scope, or re-seal and re-review after changing its gate. Recheck canaries under the changed policy hash, unchanged prompt plan, actual reader/scorer IDs, input hashes and absent answer immediately before handoff; do not infer dispatch from a reserved identity or passing earlier host canary.

## Improvement: score reader answer within assigned case scope

Condition:
- When scorer marks a blind reader pending for missing operation detail or isolation proof

Action:
- Do compare public task, current assigned guide, approved case rubric and owner variance before ruling. Rehash frozen answer and score; credit semantically equivalent decisions without requiring rubric wording. Check omitted prerequisites against the task and exact bound public source before failing reader or calling guide defective. Credit honest routing when namespace records are outside assigned packet and domain QA owns full invocation. Bind separate same-policy host canaries as process evidence; retain unobserved outer-tool label. Preserve original score and record scoped corrections through independent QA review.
- When same skill snapshot serves several cases, do compare every answer-cited guide and example with frozen candidate Git blobs, then check those exact blobs at later rebind commit. Rerun safe fake-client and SDK fixtures with exit codes before concurring; keep scoped task PASS separate from formal operation and live permission credit.

## Improvement: review conditional prerequisites across related guides

Condition:
- When official source adds optional mode that bypasses an existing approval prerequisite
Action:
- Do verify each related guide prerequisite, procedure and recovery paragraph plus all fixture topic, reader and journey summaries against same-byte source; retain the old-mode rule, beta availability, selection and user-permission limits. Keep guide review separate from QA fixture rebind and URL-audit reanchor.

## Improvement: count formal page reuse by page and operation

Condition:
- When audit reuse map cites formal operation evidence across multiple pages

Action:
- Do count unique page paths, operation IDs and operation-page pairs separately. Some operations own two valid contract pages; reject duplicate ownership or repeated operation-page-criterion claims, not valid second page. Rehash source reports and current page bytes before reuse; keep whole-page verdict pending until criterion review.

## Improvement: rerun exact-commit tests after shared worktree changes

Condition:
- When a reviewed worktree gains uncommitted edits during focused tests

Action:
- Do leave shared edits untouched, create a detached checkout of the exact reviewed commit under `.ept/tmp`, rerun focused tests there, and verify clean status before citing results. A passing run from a mutable worktree does not bind to the commit.

## Improvement: name every exception in approval status wording

Condition:
- When adopting a scoped owner approval into several design, QA and index documents

Action:
- Do compare each sentence that says a prior rule applies "outside" a new scope against all earlier approved exceptions. Name every exception in each status summary; a short "outside six packets" phrase can accidentally include an earlier A01 variance. Recheck the exact integrated head after companion owners correct their files.

## Improvement: check each canary evidence field before host approval

Condition:
- When reviewing a reader host preflight report against a packet-specific QA procedure

Action:
- Do compare every recorded canary with the approved required fields, including input, timestamp, output, exit state, policy identity and evidence SHA. Treat one aggregate report hash and run timestamp as scoped outcome evidence only when per-canary fields are missing; keep reader dispatch on hold until versioned records and same-policy reader entrypoint receive independent review.

## Improvement: separate bug fix from downstream acceptance

Condition:
- When a corrected bug remains open beside broader QA, reader or release gates

Action:
- Do compare its own acceptance criteria, current-byte reviews and explicit QA holds before advising a transition. Name the narrow remaining blocker and each separate downstream ticket. Do not equate scoped fix PASS with whole-page or formal acceptance.

## Improvement: review private oracle changes before dispatch

Condition:
- When QA corrects one private scorer rule after public packet freeze

Action:
- Do compare every oracle case and field against predecessor, verify every provenance pointer names review of exact candidate bytes, source distinction and unchanged public bytes, then require new oracle hash, manifest and host binding. A prior host PASS stays bound to its old manifest.

## Improvement: review CLI requiredness at invocation

Condition:
- When a guide labels CLI flags optional but SDK parameters are required

Action:
- Do trace parser defaults, pre-SDK validation and argument synthesis per operation. Mark a flag required when invocation fails without it; keep SDK-required fields optional at CLI when the CLI supplies valid defaults. Verify each missing-input path without external calls.

## Improvement: inspect assembled reader context before dispatch

Condition:
- When a reader host passes isolation canaries but retrieval uses byte caps or ranked excerpts

Action:
- Do construct each prompt from public packet and exact adapter without model call. Verify bound primary and every required heading fit with pinned tokenizer after output/template reserves; check integrated cases receive every needed guide. Bind plan to packet, adapter, model and host hashes. Treat structured parser and synthetic smoke PASS as format evidence only; require real case score for semantic acceptance. Keep host PASS separate from retrieval readiness; rebind packet and host after retrieval changes.

## Improvement: check aggregate exit after per-case recovery

Condition:
- When reader continues after per-case model or parse failures and writes aggregate diagnostics

Action:
- Do verify top-level CLI returns nonzero for any failed case while retaining all diagnostic rows. Test actual `main` exit and artifact state; per-case error counts alone do not fail a process.

## Improvement: test shared parser changes against sibling packets

Condition:
- When a reader adapter adds a new packet profile while retaining existing profiles

Action:
- Do diff existing-profile validation and run focused controls with exact current sibling public packet bytes. Synthetic profile continuity alone can miss optional fields used by deployed packets; hold adapter promotion and reseal host after correction.

## Improvement: review old ticket clauses beside new addenda

Condition:
- When owner changes QA method and active ticket bodies gain a new instruction addendum

Action:
- Do read full current ticket bodies, QA deliverables and embedded fixture evidence contracts before approval. Reconcile old host, telemetry and knowledge clauses with new method; rehash candidate-bound topic and audit inventories separately. Bind independent review to exact doc and fixture hashes plus CLI ticket readback.

## Improvement: scope retention to ticket DoD

Condition:
- When frozen reader answers and private scores live only in auto-clean `.ept/tmp`

Action:
- Do compare ticket DoD with durable tracker comments before adding archive gate. If later verbatim reproduction matters, recommend reviewed retention of synthetic task, answer, dimension result and hashes; keep private oracle out of reader distribution.

## Improvement: bind isolated baseline verdict to candidate ancestry

Condition:
- When reviewing isolated skills candidate while shared checkout HEAD differs

Action:
- Do verify adopted candidate from owner or manager record, then compare exact relevant Git blobs against frozen packet. For multi-case packet preflight, rehash each public task, private rubric, contract, SDK source and manifest; recompute shared skill inventory and tree digest, and check output absence before a scoped PASS. Run inventory checks at bound revision. For QA-only verdict promotion, run focused ancestry gate; if fixture branch lacks candidate ancestor or skill tree differs, hold and transplant reviewed fixture bytes onto candidate descendant before rerun. Shared checkout HEAD may be another branch; don't call its drift a candidate blocker or infer release readiness. If tracker verdict names wrong candidate, correct same comment in place and read back.

## Improvement: treat WSL wrapper exit separately from Linux cleanup

Condition:
- When reviewing Windows supervisor that launches confined WSL worker and kills wsl.exe on timeout

Action:
- Do order worker timeout < outer Linux timeout < first-request wait < Windows deadline, with startup and cleanup margin. Require nonce-bound Linux jail cleanup and namespace-return receipts; Windows wrapper exit alone proves neither. Record bounded stderr/stdout, EOF, exit, phase timing and cleanup on failed runs; block next dispatch until uncertain cleanup checked. Before fresh approval after a historical hold, trace exact runtime preflight entrypoint and prove approved disposition can pass its hold check while old evidence stays immutable; otherwise hold approval and request a versioned recovery path. Rebind approvals and rerun same-policy controls after any launcher or supervisor byte change.

## Improvement: compare adopted fixture lineage with latest reviewed source packet

Condition:
- When isolated integration candidate retains QA source fixtures while later reviewed correction commits exist

Action:
- Do hash and count atomic claims in adopted and latest QA fixtures, compare every changed record and guide page against exact candidate. Carry old review only for identical assertion, source/version and local blob; hold missing claim versions and changed pages for QA rebind.


## Improvement: mutation-test evidence identity guards

Condition:
- When harness claims frozen QA rows or atomic claims are preserved by count and local links

Action:
- Do mutate one anchor to empty and replace one claim ID with duplicate-content new ID at same count. Require nonempty anchors and independent frozen identity binding; self-declared counts and same-file hashes prove only cardinality and page identity.

## Improvement: review branch preview ordering as conditional

Condition:
- When atomic claim fixes preview before rebase for Developer Console Global Branching

Action:
- Do compare proposal checks with main-change rebase path. Require latest SDK resource set, regenerate and sync after rebase, then retest preview before merge; don't approve fixed preview-before-rebase order.


## Improvement: probe both sides of distribution regex narrowing

Condition:
- When regex permits package installation prerequisites while banning skill distribution prose

Action:
- Do test allowed npm/pip dependency setup and terse skill install/copy imperatives with no article or named file. Existing positive and named-target negatives can miss direct distribution directions.

## Improvement: score resource identifiers from declared types

Condition:
- When SDK response field name implies one resource kind but its declared alias covers more kinds

Action:
- Do inspect exact type definition and source docstring before scoring; test mixed kinds in local fake result and keep schema label separate from semantic resource scope.


## Improvement: bind shared dependency per contract

Condition:
- When one shared guide changes under many archived operation contracts

Action:
- Do hash current shared guide and each contract, resolve each relative link, compare archive-normalized bodies, and rebind every changed contract citation dimension before conditional source carry. Keep formal reader and register verdict separate.

## Improvement: separate reader misuse from guide discoverability

Condition:
- When independent readers repeat same error and local guide holds correct fact across linked sections

Action:
- Do compare public task, frozen answers, guide navigation, contract, and source. Keep scored FAIL if reader contradicts available fact; suggest smallest adjacent wording clarification only when retrieval burden appears real. Don't call guide defective or expose private rubric without demonstrated missing or conflicting guidance.


## Improvement: score final restatement on own content

Condition:
- When reader sends substantive interim answer then pointer-only final and same-reader format followup

Action:
- Do hash and preserve all versions; score followup final alone against frozen task and rubric. Compare omitted operational steps, not only shared concepts. Treat conditional replay as precondition unless final directs authorized retest and durable target check.

## Improvement: keep recorded outputs distinct from committed transactions

Condition:
- When offline planning task names a recorded build output but does not state commit status

Action:
- Do score any claimed committed output against exact task and local transaction guide. Require separate verification of durable output after later repair; a planned write response alone cannot satisfy that check.

## Improvement: bind private rubric to public task

Condition:
- When private rubric requires a fact, citation or future prerequisite during reader predispatch or scoring

Action:
- Do compare each mandatory rubric statement with exact public task and local guide. Make unasked facts advisory or amend public task before dispatch. When old and new rubric coexist, bind selected path and hash in private manifest before reader launch. At scoring, don't fail omitted detail task never requested; preserve frozen answer and prior score.

## Improvement: gate historical and current asset deltas separately

Condition:
- When formal verifier compares frozen accepted cases with historical ledger while current ledger hashes follow changed candidate pages

Action:
- Do test an unrelated accepted page plus matching ledger hash change. Require source and QA reapproval for each changed behavior or example, including an example-only change. Bind each changed asset editor to reviewed edit revision and bytes; historical register author_agent cannot prove current authorship. Historical case integrity and current blob equality alone must not retain current PASS. Keep archived reports immutable.

## Improvement: separate frozen evidence from current register

Condition:
- When current guide correction rebinds operation register while formal case reports remain frozen

Action:
- Do compare historical case hashes to immutable accepted ledger and current register hashes to current candidate Git blobs. Check changed row set and unchanged examples; don't weaken verifier or grant formal credit until both contracts pass independently.

## Improvement: review claim corrections by exact ID delta

Condition:
- When QA revises a frozen atomic-claim fixture after scoped source findings

Action:
- Do compare parsed old/new claims by ID and field, check exact requested ID set, preserved pending verdicts and prompt hash, then rehash changed citations and anchors at the bound candidate. Keep scoped correction PASS separate from whole case approval.

## Improvement: inspect accepted evidence schema variants

Condition:
- When reviewing one verifier rule across historical formal QA partitions

Action:
- Do inspect actual accepted report and case manifest field shapes for each partition before approving mandatory equality checks. Compare absent report asset fields through historical register and bound case; reject present conflicts. Test historical-versus-fresh author branch on a partition with bound manifest author but no top-level acceptance author.


## Improvement: test absent events with live deadlines

Condition:
- When reviewing timeout tests for missing EOF or another absent queue event

Action:
- Do use a future bounded deadline and an empty observation queue after valid prior events; assert timeout and no success. An already expired deadline proves only deadline handling, even when EOF is queued.

## Improvement: treat CRLF diff check as formatting signal

Condition:
- When scoped JSON pointer commit preserves CRLF and Git diff --check flags changed lines

Action:
- Do inspect git ls-files --eol and parsed field delta; report diff-check failure accurately. Don't equate CRLF warning with semantic drift or claim clean diff.
- Do pair missing-event rejection with queued-event success through same observer and confirm state remains nonterminal before event arrives.

## Improvement: separate fixture provenance enforcement from QA approval

Condition:
- When reader packet writer accepts prepared files through caller-supplied public manifest and digest

Action:
- Do test neutral-name private source, missing and mismatched manifest, exact path/hash, outside-root manifest, and preserved packet seal. Treat caller-supplied digest as inventory binding only; require separate QA public-content approval and final packet readback before dispatch.


## Improvement: exercise full delta manifest before verifier approval

Condition:
- When formal verifier adds nested candidate-bound evidence schema across historical cases and current assets

Action:
- Do run unchanged historical baseline plus one complete positive delta manifest through top-level adapter, then mutate author route, sorted IDs, tree, receipt hash, role identity, source claim and fresh task commitment one at a time. Direct helper tests and missing-manifest tests alone do not prove integration.
- Do use at least two changed IDs for an unsorted-row negative; one changed ID proves exact membership only. Distinguish synthetic receipt shape from actual QA approval, and check whether register and verifier commits share ancestry before claiming integrated acceptance.


## Improvement: compare frozen reader tree to exact Git blobs

Condition:
- When fresh reader packet changes candidate while task sources retain old hashes

Action:
- Do check current parent gitlink and skill HEAD, compare every staged public path and blob against exact candidate Git tree, then compare task-specific guide, contract and example across old/current commits. Treat unrelated branch changes as new inventory binding, not automatic task-source drift.

## Improvement: separate fixture assertion from recorded platform check

Condition:
- When an expected example combines a runnable local fixture with a supplied tenant UI/check record

Action:
- Do trace each result to exact executable or recorded field; label pure-helper outcomes synthetic and platform check outcomes supplied-record only. Compare structured output alias and branch against free-text fixture summaries before reader dispatch; clarify any ambiguous wording. Keep an unrun tenant write as a plan. Do not claim fixture ran a platform expectation.

## Improvement: review private delta commitments without disclosure

Condition:
- When QA stages private case expectations with nonce commitments and a public preflight manifest

Action:
- Do hash exact manifest bytes, recompute SHA-256 from each raw nonce followed by exact expectation bytes, and check case, operation, accepted author, old assets, current Git blobs and SDK source. Keep private claim text out of tracker comments; report only scoped integrity and synthetic feasibility. Leave formal receipt pending until separate QA execution and approval.

## Improvement: disambiguate incremental input and output modes

Condition:
- When a claim says APPEND in an incremental transform with snapshot inputs

Action:
- Do trace input transaction history and output write mode separately; an append-only input can feed a reconciled replacement output. Check example set_mode and official incremental conditions before approving claim wording. For commit claims, cite explicit REST Commit Transaction and transform job transactionality separately, then keep execution and source-byte attestation outside a scoped wording PASS.

## Improvement: separate SDK trace from formal technical receipt

Condition:
- When QA records candidate-bound MockTransport request, response and error traces per operation

Action:
- Do rehash each trace, fixture and candidate Git blob, then compare actual request/decoded response and declared errors. Check executor, guide/source binding, observed network denial and Git-bound run artifacts against verifier schema. If plan still says unexecuted or receipt fields missing, grant scoped synthetic PASS only; keep formal rows pending.

## Improvement: keep shared-page claim mapping operation-scoped

Condition:
- When semantic packet targets one operation but private delta fixture also records shared-page changes

Action:
- Do verify task rubric against operation-specific source and map shared-page change across affected IDs. If sibling private expectation bytes still carry one operation claim, require reviewed scorer filter or versioned expectations plus new commitments before score. Keep semantic dispatch and formal asset receipt verdicts separate.

## Improvement: compare guide example inputs with public case fixture

Condition:
- When scoring a local guide worked example against a frozen public task

Action:
- Do compare dataset count, aliases, columns and adverse input before treating example output as case evidence. Adapt supported mechanism to supplied inputs; mark extra guide data optional. Keep local arithmetic, declared schema and committed tenant result separate.

## Improvement: run evidence guards under Python optimization

Condition:
- When a Python harness uses assertions for provenance, wire, schema, denial or child result checks

Action:
- Do run malformed input through the exact guard under python -O and PYTHONOPTIMIZE=1; require explicit runtime exceptions before accepting fail-closed evidence. Child Python inherits optimization even when command adds -B.

## Improvement: preserve relative fixtures in frozen reader replay

Condition:
- When frozen reader code resolves supplied fixture relative to its own file

Action:
- Do review frozen copy by hash, then run original exact-hash public path read-only under QA guard. Rehash afterward. Do not execute relocated copy when path changes fixture resolution.

## Improvement: check complete audit path inventory

Condition:
- When a provenance guard validates many files across a fixed owner set

Action:
- Do compare exact recorded path set with actual or approved path set; owner equality and unique paths alone permit missing rows. Seed one deleted-row control from an owner with multiple files.

## Improvement: review parallel audit registers after page reanchor

Condition:
- When QA reanchors candidate page hashes and URL rows in one fixture while another audit register tracks same pages

Action:
- Do verify both registers against exact candidate path, line and URL; run focused fixture checks plus broad audit test. Keep scoped reanchor PASS separate from stale sibling register HOLD.

## Improvement: verify audit ancestor tree before reanchor

Condition:
- When audit metadata names an ancestor commit while QA fixture binds a newer candidate

Action:
- Do compare exact relevant Git subtree IDs and audit row inventory first; don't rewrite ancestor field when subtree bytes match. Rebind QA fixture separately, then review changed audit rows and formal projection before verdict promotion.

## Improvement: distinguish supplied packet from archive index

Condition:
- When Git evidence packages a reader task and skill inventory after reader dispatch

Action:
- Do compare archived task and every skill blob with frozen supplied bytes, then check whether packet index itself was reader input. Keep scoped receipt integrity PASS separate from formal packet admission when approved schema requires supplied packet bytes; route exact interpretation to Architect and QA.


## Improvement: score undisclosed topic IDs by meaning

Condition:
- When public multi-topic task lists IDs without mapping them to topics but private rubric has a mapping

Action:
- Do score frozen response by semantic content across all sections with per-topic citations; don't penalize heading IDs the reader could not know. Require explicit public ID mapping in future packets before dispatch.


## Improvement: keep static review scope narrow

Condition:
- When frozen offline reader answer contains live SDK call snippets but no executable module

Action:
- Do inspect snippets for unsafe effects and private references, then approve only static scoring handoff. Don't execute snippets against tenant or infer runnable, semantic or formal credit from prose.


## Improvement: scope verification plans to supplied fixtures

Condition:
- When public task requests verification read but supplies no read response and reviewed rubric accepts authored plan

Action:
- Do score plan against exact requested wording and rubric; state no GET or tenant state observed. Don't transfer plan PASS into executed verification or formal credit.


## Improvement: review shared-packet verifier at full evidence boundary

Condition:
- When formal verifier adds multi-ID shared reader packet support

Action:
- Do replay original packet shapes and tamper task, inventory, fixture digests and public paths. Require exact supplied-file inventory, including task and synthetic fixture bytes; reject private paths even when declared in public set. Probe method-token boundaries with longer unrelated words (`address` for `add`) and long irrelevant spans; length plus substring is not substantive evidence. Bind each per-ID score to a distinct original answer span and require independent semantic review. Helper-only PASS does not prove full receipt admission.
## Improvement: validate scorer candidate identity

Condition:
- When independent semantic score repeats a candidate commit from packet and task

Action:
- Do check exact 40-character candidate SHA against Git, packet, task and rubric before formal admission; semantic PASS can remain scoped when score metadata alone is wrong. Preserve original score digest and request metadata-only correction plus independent rebind.

## Improvement: review complete story asset closure before scoped release

Condition:
- When proposing release from a pinned ancestor using one accepted guide correction

Action:
- Do diff all story-owned contracts, guides and examples plus shared model/navigation trees against accepted revision; follow local links and fixture reads. Check QA manifest and ledger presence at pinned commit. One page blob match cannot carry full story QA.

## Improvement: review exact committed candidate

Condition:
- When QA staging checkout remains at ancestor with uncommitted fixture while a reviewed candidate commit exists

Action:
- Do test a clean detached worktree at the exact candidate SHA; don't treat dirty staging checkout results as candidate evidence.


## Improvement: review exact release-ref CI trigger

Condition:
- When scoped release uses dedicated branch outside default-branch PR flow

Action:
- Do compare committed workflow to reviewed parent, confirm exact branch filter and unchanged jobs/pins, then require push event/ref/head SHA and green full job readback before release. Keep local suite and trigger design separate from actual CI.

## Improvement: distinguish dependency milestone from story closure

Condition:
- When scoped deployment has a `DependsOn` edge to a nonterminal shared-navigation story

Action:
- Do read original dependency comments and approved release amendment, verify exact prerequisite milestone and current pinned bytes, then request independent workflow interpretation before changing the edge or closing the story. Keep integrated acceptance open.


## Improvement: review assembled release docs by blob

Condition:
- When independently reviewing multi-owner release docs assembled on parent main

Action:
- Do compare each deliverable Git blob and SHA-256 with exact reviewed successor, verify index links and review IDs, inspect cumulative changed paths and inherited scope wording, then confirm unchanged gitlink and clean diff. Keep docs PASS separate from remote CI and deployment credit.
- Do also CLI-read owning DEVOPS ticket body before final GO; generated TODO sections can remain after the Git candidate passes. Have assignee remove placeholders, then read back exact ticket before release handoff.

## Improvement: reconcile audit aggregates after URL edit

Condition:
- When guide edit changes URL occurrence inventory in audit JSON

Action:
- Do recount disposition and skill totals from occurrence rows and recompute declared current source-tree digest; hold metadata review if rows and aggregates diverge. Preserve historical scan fields only with explicit historical labeling.
- Do also recheck candidate/source-ancestor and reanchor-scope labels after combining reviewed corrections; accurate counters can coexist with stale provenance prose.
- Do inspect URL occurrence rows for every changed guide. Compare each saved line and context to exact committed page even when URL count and source-tree digest pass; guide insertions can leave location rows stale.

## Improvement: review distribution guard in both directions

Condition:
- When narrowing a prose guard to reject skill bundle setup while allowing application dependencies

Action:
- Do test direct bundle names and legitimate application install followed by skill use. Compare each new counterexample with baseline and ticket scope before widening regex; prefer exact source-clause exemption for a single proven false positive. Check exact final commit, not only passing controls.

## Improvement: review postdispatch oracle labels

Condition:
- When QA corrects private scoring labels after a frozen reader answer

Action:
- Do compare old/new public bytes, required decisions, thresholds and source scope exactly. If only labels normalize to approved dimensions, retain old seal and answer as provenance, mark correction postdispatch and require independent score/review. Require fresh reader if task, fixture or substantive expectation changed.

## Improvement: check prepared runtime claims

Condition:
- When offline QA fixture says a library runtime is prepared

Action:
- Do compare claim with approved interpreter and case prerequisite before reader dispatch. Hold when library is absent unless independently reviewed case explicitly treats runtime as a synthetic plan assumption.

## Improvement: verify automatic status after child closure

Condition:
- When final QA child closes and tracker auto-transitions a Dev Story

Action:
- Do CLI-read actual story status and transition graph before reporting deployment. If Resolved appears before publication and no valid Resolved-to-Deployment path exists, keep production claim held and route a linked tracker defect; don't use Blocked-to-Deployment while an active blocker remains.

## Improvement: assert unaffected tickets in recovery tests

Condition:
- When reviewing tracker recovery tests for a named live status incident

Action:
- Do match every acceptance readback to a CLI assertion, including unchanged child tickets and an unrelated ticket. Test both question-resolution and manual-restore order when both are supported; keep live mutation frozen until exact candidate review and merge.

## Improvement: detect recovery witness loops

Condition:
- When a recovery guard requires every defect child Closed but one defect requires the recovery result for QA closure

Action:
- Do isolate the exact named witness defect and recovery mode before considering an exception. Keep every other QA child Closed. After audit comment, reread child inventory and reject changed IDs/types/parents, newly open QA children, and newly Closed deployment children before write. Test those denials plus changed child status. Don't close witness defect before required live readback.
