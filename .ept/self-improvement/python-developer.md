# python-developer — improvement memory

## Improvement: resolve worktree destination before add

Condition:
- When creating isolated Git worktree with `git -C <repo> worktree add` and destination intended under workspace `.ept/tmp`.

Action:
- Do pass verified absolute destination path. Relative destination resolves from `-C <repo>` and can create nested `.ept/tmp` unexpectedly. Read back `git worktree list` before reporting path.

## Improvement: circular-import when registering cross-module exception mappings

Condition:

- When adding an exception-class → exit-code (or similar) mapping inside `error_serializer` (or any low-level module) for an exception defined in a module that imports FROM that low-level module (e.g. `access_control_guard` imports `EXIT_ACCESS_CONTROL` from `error_serializer`).

Action:

- Do the import lazily inside the registration function (`_register_sdk_exceptions`) wrapped in try/except, never at module top level. This breaks the cycle because the function runs at import time only after the constants it depends on are already defined. Place the registration BEFORE any early `return mapping` in the same function so it always executes.

## Improvement: BUG-SUB-004 exit-code 8 gap pattern

Condition:

- When an exception type is documented in an exit-code taxonomy (ADR-001) with a constant (`EXIT_ACCESS_CONTROL = 8`) but `serialize()` returns the default code instead.

Action:

- Check `_EXCEPTION_TO_EXIT_CODE` map population and whether HTTP-classification fallback applies. No-HTTP-status exceptions (AccessControlError) must have an explicit map entry; the HTTP path cannot rescue them. Add a regression test that asserts BOTH the code AND the full stdout envelope (type, exit_code_name, message, call_id).

## Improvement: stdout-capture fixture is fragile for print_to_stdout=True

Condition:

- When writing an envelope test that uses the suite's `stdout_capture` autouse fixture with `print_to_stdout=True`.

Action:

- Do inline stdout capture (io.StringIO + try/finally restore) inside the test instead of relying on the shared fixture, which may be reset/ordered unpredictably across tests in the same class.

## Improvement: tests using a non-production calling convention can mask spec bugs

Condition:

- When a shared component has a canonical env-var transformation rule documented in the spec (e.g. SRS §5.2 `{NS}_{CLASS}_{OP}` kept verbatim) but existing unit tests call the component with a synthetic/humanised convention (e.g. `check("datasets", "create_dataset")` instead of `check("dataset", "create")`).

Action:

- Do align unit-test call arguments to the production calling convention that matches the env vars the tests set; don't let tests rely on internal verb-parsing heuristics to bridge the gap. When fixing a transformation bug, grep the test suite for ALL call sites of the affected method and verify each one matches its asserted env keys under the corrected code, because the old buggy behaviour may have made mismatched conventions pass by accident.

## Improvement: check isinstance(dict) before hasattr for dict-key extraction

Condition:

- When extracting a value from a response that can be either a dict or a Pydantic-style object, and the key name (e.g. "items", "next_page_token") could shadow a built-in dict method or vice versa.

Action:

- Do branch on `isinstance(response, dict)` (and `isinstance(response, list)`) BEFORE any `hasattr(response, <key>)` check, because every dict satisfies `hasattr(response, "items")` via its bound `.items()` method, returning the method object instead of the keyed value.

## Improvement: verify artifact/glob fixes against real build output, isolate with diff -w

Condition:

- When fixing a defect in a tracked config/workflow file (e.g. a publish.yml artifact glob), especially when the working tree already carries uncommitted whitespace or line-ending drift from earlier sessions.

Action:

- Do confirm the artifact format against real on-disk build evidence (e.g. `.ept/tmp/conda-channel` output) before editing, and confirm the change is content-only with `git diff -w` so pre-existing whitespace noise is not mis-attributed to your edit or accidentally broadened.

## Improvement: git diff --check flags CR at EOL when cr-at-eol not set

Condition:

- When fixing a trailing-whitespace gate failure (git diff --check) in a repo with mixed line endings (core.autocrlf=false, no .gitattributes, no cr-at-eol), where added lines end with CRLF while unchanged lines stay CRLF.

Action:

- Do strip trailing whitespace including the CR from the flagged added lines only (keep unchanged line endings intact), then re-verify with the exact gate command. Tools that append to project files (self-improvement memory appends, subagent memory updates) can re-introduce flagged lines, so re-run the strip and the gate after all such appends, as the last step.
- Do serialize tracked LF JSON with `Path.write_bytes()` on Windows. `Path.write_text()` can convert every LF to CRLF, turning a scoped metadata edit into a whole-file diff.

## Improvement: hygiene test forbids `_cli.py`/`scripts/` in SKILL.md, not in references

Condition:

- When authoring doc-only skill content that splits operation detail into `references/*.md` and cites the CLI parser path (e.g. `.../scripts/pal_found_<ns>_cli.py`) as a source locator.

Action:

- Do keep parser/`scripts/` source locators OUT of `SKILL.md` (the repository-hygiene test scans only `pal-found-*/SKILL.md` for `python ..._cli.py` / `scripts/`) and place those source pins only in `references/*.md` parts, which the test does not scan.

## Improvement: batch `update --status` commands can ^C after already completing server-side

Condition:

- When running two chained tracker commands in one terminal call (e.g. `update --status Open; update --status "In Progress"`), the second can render as `^C` while the server already applied both transitions.

Action:

- Do verify actual current status with `get <id>` after a ^C in a chained batch before retrying; do not assume a failed transition. Re-running a now-invalid transition (`In Progress -> Open`) is the tell that the batch already succeeded.

## Improvement: validate CLI create arguments against SDK signature

Condition:

- When a CLI operation wraps an SDK create method and fails because a required SDK argument is absent.

Action:

- Do compare the local SDK docs and installed method signature, then test both parser requirement and exact async SDK call arguments.

## Improvement: preserve cursor semantics for SDK async iterators

Condition:

- When a CLI exposes page tokens for an SDK method returning `AsyncResourceIterator`.

Action:

- Do use the SDK's public raw-response wrapper to fetch and decode one page per request; test an empty page with continuation, the initial cursor, page bounds, and the returned next cursor across affected operations.

## Improvement: document CLI page shape, not SDK page model

Condition:
- When source-backed skill records describe paginated operations

Action:
- Do inspect CLI pagination helper and formatter before writing result guidance. State stdout item list, stderr continuation metadata, and SDK page model separately; check empty pages with a continuation token.
- Do explain each newly listed paging flag in a parameter note outside the input inventory; the offline gate requires guidance for every flag and a flag name alone does not tell readers its effect.
- Do retain SDK page fields needed to interpret records as ordered per-page stderr metadata, and test item order plus metadata order across multiple pages.

## Improvement: check resource aliases before narrowing target prose

Condition:
- When an SDK operation accepts a resource RID alias and examples show only one resource type

Action:
- Do read the alias definition and docstring, then describe all supported resource categories in behavior and input guidance. Label a narrow example as one valid case.

## Improvement: isolated SDK reader acceptance

Condition:

- When source-blind SDK reader task requires independent namespace acceptance

Action:

- Do copy owning skill into isolated snapshot, hash snapshot and prepared SDK, run public composed FoundryClient routes through denied-network fake transport, and label detached resource fixtures as smoke only.

## Improvement: inspect iterator API before rejecting page access

Condition:

- When SDK method annotation says `ResourceIterator` but guide reads `.data` or `.next_page_token`.

Action:

- Do inspect iterator class properties and page-fetch timing, then run guide call through composed client MockTransport before filing route defect. Return annotation alone insufficient.

## Improvement: measure example coverage without test files

Condition:

- When docs examples need unit coverage but hosted runtime modules unavailable.

Action:

- Do measure non-test modules with `coverage report --omit '*test*.py'`; invoke actual entry points through narrow dependency stubs and assert rows, modes, and failures. Label hosted runtime unexecuted.

## Improvement: semantic schema checks before example writes

Condition:

- When prepared-runtime example groups or sums pandas values before a dataset write.

Action:

- Do test nonnumeric input and output values against actual example code; reject wrong types before write with a check that still runs under optimized Python. Coverage percent alone cannot prove valid output schema.

## Improvement: SDK source fences versus offline reader prose

Condition:

- When writing offline API model or guide pages from pinned SDK or upstream type definitions, especially where raw source retention is barred

Action:

- Do keep exact SDK source in fenced blocks where allowed, add complete local meaning in reader prose, and record per-symbol source/page hashes with independent review pending. When raw upstream bytes cannot be retained, fetch a pinned URL in memory, record retrieval method, response metadata, byte SHA-256, and source location; keep formal source PASS pending approved protocol and independent review. When a Python alias is `Any`, inspect nested upstream types and builder code for field shape and generated-key semantics, then emit source-backed valid JSON examples. When type allows fields a concrete builder omits, describe builder output separately from type capability. Check source fidelity separately from prose tests that normalize optional attribution links.

## Improvement: root SDK mock transport must cover lazy clients

Condition:

- When testing an operation through public FoundryClient with a patched HTTP-client constructor

Action:

- Do keep constructor patch active through nested resource access and request; root client constructs resource clients lazily. Assert fake transport handled request before claiming offline success.

## Improvement: compare inventories to distributed records

Condition:

- When testing preservation of documented operation IDs against frozen baseline

Action:

- Do extract IDs from actual distributed operation headings and compare exact sorted hash; don't hash another frozen constant as the "actual" result.

## Improvement: prove a merge conflict resolution is byte-exact

Condition:

- When resolving a merge conflict by taking one side wholesale (e.g. `git checkout --theirs -- <path>`).

Action:

- Do prove the resolved file equals the intended side's blob: `git hash-object <path>` and `git ls-files -s <path>` (stage 0) must match the blob sha that `git merge-tree --write-tree --messages <ours> <theirs>` reported for that side. Then scan the whole tree with `git grep -E '^(<<<<<<<|>>>>>>>)'` and confirm `git diff --name-only --diff-filter=U` is empty. Also record why the resolution is safe by diffing both conflict sides, not by asserting it.

## Improvement: classify unrelated broad-suite failure

Condition:

- When a broad test run fails in a test outside the scoped changed files, including after a merge.

Action:

- Do record the full run exit and exact failing case, rerun that case, and compare changed paths or Git blobs. Don't call the broad suite green after a passing rerun or attribute the failure to the change without proof. If the case repeats, reproduce it on the pristine base in a throwaway worktree and compare the relevant blobs before classifying a regression.

## Improvement: don't force a blocked review ticket open to satisfy a DoD

Condition:

- When a Development DoD requires a CodeReview sub-task with a relates-to link, but the only candidate review ticket is paired to a different, still-open DEV ticket (holds a Blocks link) and is therefore Blocked.

Action:

- Do create the bidirectional RelatesTo and the Blocks links to the candidate review, then document in a handoff comment that the review cannot be opened without violating its own gate, and recommend the scoping decision to the manager. Don't move the blocked review to Open and don't create a duplicate review ticket unilaterally.

## Improvement: uncertain REST write fixture

Condition:

- When offline SDK guidance handles a lost upload or commit reply

Action:

- Do mutate fake server state before raising transport timeout, reconcile through known RID and staged or branch reads, and assert exactly one mutation; never let a passing fixture hide automatic replay.

## Improvement: unmeasured ticket time

Condition:

- When subtask DoD requires time in frontmatter but actual contributor hours were not measured

Action:

- Do ask responsible lead for workflow treatment before Resolved. If approved, enter only a measured partial minimum in `time_spent_hours`, name its exact interval in a comment, and exclude unknown historical hours. Don't copy one subtask's interval to another or substitute estimate hours.
- Do start a clock interval for each bug before its verification work; record its end before switching bugs. Do not divide a shared interval retrospectively when bug-specific effort is required.
- Do check prior time evidence before changing `time_spent_hours`; zero is placeholder for unmeasured history, not actual elapsed time. Never enter plausible hours as measured time.

## Improvement: integer request timeout cannot certify wall deadline

Condition:

- When SDK request timeout accepts positive whole seconds and app promises a shorter elapsed-time budget.

Action:

- Do stop before call if fewer than one whole second remains; pass integer timeout no greater than remaining whole seconds; recheck clock after response before claiming complete. Preserve partial result on overrun and test slow or noncooperative transport. Don't promise hard preemption of a blocking call.

## Improvement: verify defect against exact integration target before re-fixing

Condition:

- When acting on a bug or code review correction against an older diagnostic commit while a separate integration candidate exists.

Action:

- Do get exact integration target SHA first, compare affected Git blobs and claims with reviewed stage, then edit only remaining defects in a worktree based on that SHA. If already fixed, don't replace stronger tests or guidance. Cite existing fix SHA, targeted result and remaining delta in tracker comment.

## Improvement: compare AST extractor corpus before handoff

Condition:
- When changing SDK model or operation reference extraction

Action:
- Do test named synthetic failure cases and compare full pinned-SDK symbol-edge and operation-seed digests against exact base. Report any changed closure before touching accepted ledgers.
- Do test both bare and alias-qualified unresolved model targets; an ast.Name-only strict check misses ast.Attribute references.

## Improvement: review-time gate count is historical not a target

Condition:

- When reviewer ACTION REQUIRED names a specific gate result (e.g. "stay 23 passed") but the suite grew since review.

Action:

- Do run the current gate, assert relevant checks pass with exit 0, report actual count and exit code as evidence; don't treat the review-time count as a target or a failure signal.

## Improvement: re-verify bug-fix artifact before advancing a QA-retested bug ticket

Condition:

- When advancing a BUG-SUB (Open -> In Progress -> Resolved -> Closed) whose fix was authored earlier and QA already posted a retest comment.

Action:

- Do independently confirm the claimed artifact exists on disk (file_search), that the cited proof file content matches the claim, and re-run the exact fixture/gate to capture a fresh exit code before writing the DoD comment; don't rely on the QA comment alone as the closure evidence.
- When the fix is a frozen blind-reader submission and QA owns guarded execution, do rehash the exact submission inventory, code, observation and audit; read the actual denial events and scoped verdicts. Name the original reader as author, keep the historical failure, and leave the formal collector to QA instead of rerunning frozen code under a new flow.

## Improvement: bug_subtask Resolved instruction requires removing own Blocks link

Condition:

- When a BUG-SUB in Resolved still has an outbound `Blocks` link (e.g. to a TESTEXEC) and the Closed DoD says "Ticket not blocked (no active blocks links)".

Action:

- Do verify parent `Contains`, question and defect links before Resolved. Use `link list <BUG-SUB>` to get the exact outbound `Blocks` ID. When QA has verified the fix and manager has not explicitly retained the block, remove only this bug's `Blocks` link, then read back bug, target and status. If manager explicitly retains it for QA reconciliation, document that closure hold. Link removal can auto-restore Resolved to In Progress; if so, document existing fix DoD and transition back before QA closes. Don't remove a sibling bug's link.

## Improvement: development Resolved -> Closed batch closure

Condition:

- When closing several `development` sub-tasks from `Resolved` after their paired code reviews already closed.

Action:

- Do pre-verify the whole batch with one `list --type development` and one `list --type codereview` (both exit 0) instead of per-ticket `get`; the output already has the Blocked column, so only run `link list <DEV>` to confirm no `Blocks` link. Missing `Contains` link from the parent story is not a Closed DoD blocker. Then per ticket: post evidence comment + `update --status Closed` (one ticket at a time). Expect `update` output `allowed_transitions: [Resolved]` and `definitions_of_done: []` as the success tell.

## Improvement: drive many tracker CLI mutations from a subprocess driver

Condition:

- When advancing many tickets (e.g. a 15-ticket unittest wave) each through several `comment create` + `update --status` calls from PowerShell.

Action:

- Do write a small Python driver in `.ept/tmp` that shells out to `python .ept/tools/tracker/tracker_cli.py ...` via `subprocess` (list args, never a shell string), run the real verification first and abort with no transitions on any non-zero exit, and stop on the first failing CLI call. Don't hand-type long Markdown `--text` in PowerShell: backticks, `"` and apostrophes corrupt it (a stray backtick made a word a command and broke the argument). Keep `\n` inside the payload; it is decoded by the CLI.

## Improvement: unittest ticket blocked by a stale parent-story block

Condition:

- When a `unittest` sub-task's parent DEV-STORY is `Blocked` because its recorded blocker (BUG-SUB/DEV) is already Closed but the story was never returned to Development.

Action:

- Do create a QUESTION sub-task addressed to tech-lead, add `Blocks` + `Question` links to the unittest ticket, then move it New -> Open -> Blocked (record blocker id + prior status as a comment) and leave it blocked. Don't verify against or fabricate closure for content whose parent is still blocked. Note: the `child_blocker_created` auto-rule cannot fire from a `New` ticket (New only allows Open/Canceled/Rejected/Duplicated), so promote to Open first and then `update --status Blocked` manually.

## Improvement: doc-content unittest verification re-run

Condition:

- When a `unittest` ticket verifies authored offline skill documentation content (not executable code) and must be re-verified before Open -> In Progress -> Resolved -> Closed.

Action:

- Do run the acceptance set = `python -m pytest tests/test_offline_skill_gate.py tests/test_documented_examples.py tests/test_skill_documentation.py tests/test_repository_hygiene.py -q` with cwd set to `pal_found_cli_skills`, plus the independent probe `python .ept/tmp/verify_wave.py <namespace>`; the probe gives frozen-op reachability, one-record-per-op, example parse, <=300-line leaves, link resolution and install block per namespace. Note pytest needs the skill-folder cwd while the tracker CLI needs repo-root cwd, so run the driver with explicit per-call cwd, not a shared shell Set-Location (the shell cwd persists across terminal calls and then breaks the other tool).

## Improvement: unittest closure advances the parent story automatically

Condition:

- When closing the last `unittest` sub-task of a DEV-STORY already in Development (DEV and CODEREVIEW closed).

Action:

- Do confirm the dev_story AT-1 rule (`all_children_reach_status`, child_filter types [development, unittest, codereview], source Development, target QA) and then verify the parent actually moved to QA with `get DEV-STORY-XXX` after the close; do not attempt a manual Development -> QA transition.

## Improvement: closing a question does not auto-unblock a hand-Blocked ticket

Condition:

- When a `question` reaches Closed/Resolved and its `Blocks` links target tickets that were moved to `Blocked` by a manual `update --status Blocked` (no persisted `prior_status`).

Action:

- Do verify the target's actual status with `list`/`get` and re-read `link list <question>` before claiming "unblocked". If the `Blocks` link is still present and the target is still `Blocked`, don't report it as unblocked: the auto rule AT-6 restores `prior_status`, which is unset for a manual block, and AT-5 (`all_blockers_cleared`) only evaluates when the blocked ticket itself is next mutated. Post the observed state and note that removing the terminal blocker's `Blocks` link and returning the ticket to its prior status is the owner's explicit `Blocked`-status step.

## Improvement: fix a leak plus harden the gate with a fail-then-pass proof

Condition:

- When a defect is "content passes the current gate because the gate pattern is too narrow" (e.g. distributed skill ships `DEV-046` while the regex only forbids `FEATURE|DEV-STORY|CODEREVIEW-<n>`).

Action:

- Do three things in one pass: (1) fix the content, (2) extend the gate pattern to the whole internal-id family (bare sub-task prefixes plus longer forms) and scan the full distributed tree (`rglob("*.md")`, not just `SKILL.md`), (3) prove the gap by temporarily injecting the label and showing the new gate fails (exit 1) while the old gate still passes (exit 0), then revert and re-run green. Report all three exit codes as evidence.

## Improvement: collision suffix overlaps author alphabet

Condition:
- When filename-based IDs combine a sanitized name with a retry suffix, and suffix characters can appear in names

Action:
- Do reserve separators outside the sanitizer alphabet, mark the new ID format, and test mixed names, same-second retries, concurrent writes, and legacy references. Do not claim exact author recovery for ambiguous legacy filenames without stored metadata.

## Improvement: verify a fix commit by extracting its tree, not the working copy

Condition:

- When a bug fix already exists as a commit on an unmerged branch and you must document root cause, fix and verification without modifying code.

Action:

- Do git archive <sha> | tar -x -C .ept/tmp/<name> into a scratch tree and run probes against that tree with PYTHONPATH=src, plus the same probe against the parent commit's tree so the defect is shown present before and absent after. Never test through the working copy, which sits on main and does not contain the fix.
- Do compare reviewed, integration and current guide blob IDs first; for documentation-only checks, prefer read-only Git blobs and in-memory arithmetic when untrusted readers lack OS isolation. Don't transplant a reviewed integration fix into an unrelated dirty worktree.

## Improvement: system python may lack project deps; use the venv interpreter for probes

Condition:

- When a scratch tree's test or probe run fails at import with ModuleNotFoundError for a project dependency (e.g. toon_format), or the system interpreter only has an older SDK.

Action:

- Do use the workspace venv interpreter (.venv/Scripts/python.exe) for dependencies and set PYTHONPATH to the exact pinned SDK overlay before running SDK-bound tests. Record both interpreter and SDK version. Do not report unpinned import or SDK-version failures as defects in the fix.

## Improvement: a reuse-free wire probe must supply schema-valid fixtures

Condition:

- When writing an independent CLI-to-wire probe for an SDK-calling CLI, with the intent of not reusing the branch's own test helpers.

Action:

- Do read the SDK schema or the branch fixtures for the exact request payload shape; a minimal placeholder config (e.g. {type: statusCheckConfig}) fails SDK validation, makes requests empty, and yields a false negative. Print exit code and captured stdout on the failure path so an empty capture is distinguishable from a real omission.

## Improvement: numbered guide navigation must not cap parts

Condition:
- When a catalog links operations to numbered resource guide parts.

Action:
- Do discover all canonical numbered siblings, test late parts and duplicate headings, and retain the documented missing-guide fallback.

## Improvement: reader guard is not a sandbox

Condition:
- When proving standalone reader isolation with Python-level network patches.

Action:
- Do test outside-file reads and native child creation with synthetic canaries; report successful escapes as failed isolation, not acceptance. Do require OS-enforced file and network boundaries for every reader runtime before semantic execution.
- Do use read-only hashes and in-memory controls when host isolation is unverified; don't run reader submissions or change shared host settings. Verify reader identity separately from frozen submission hashes.
- When current host is approved for fixture acceptance, do run a separate synthetic probe through actual reader host: deny DNS, socket, HTTP and unlisted workspace reads; prove fake transport success and reject wrong helper SHA. Do label this process-level regression only; leave fresh named-reader submissions and formal scoring to QA.

## Improvement: review audit provenance beyond passing checks

Condition:
- When refreshing source-review metadata after guide changes.

Action:
- Do distinguish prior full-page review from scoped change review, mark superseded findings, and verify cited test scope independently. Do record local tests separately from remote CI; request publication authorization before any push.
- Do obtain a fresh reviewer verdict after addressing independent findings; pin corrected file hashes and retain source-version uncertainty. Passing text checks do not approve semantic accuracy.

## Improvement: require reviewer identity explicitly

Condition:
- When validating independent review metadata.

Action:
- Do require nonempty reviewer identity before comparing it with author; test missing, empty, same and distinct reviewer values.

## Improvement: review universal claims across related sections

Condition:
- When skill guidance claims one access, release, or recovery rule applies to every operation in a namespace.

Action:
- Do compare each operation's pinned SDK route and identifiers before writing broad prerequisites; separate user-scoped, parent-scoped, and resource-scoped calls. Check related result and recovery prose for same claim, then request independent review of corrected immutable candidate.

## Improvement: forward-reference checks must distinguish type syntax from values

Condition:
- When validating SDK model/error closure from Python AST and string-valued annotations.

Action:
- Do fail on unresolved qualified symbols in annotation expressions, including compound strings. Skip Literal subtrees in every string-extraction pass, including the permissive graph pass; a matching model name inside Literal must not become a dependency. Keep separate extraction of source-backed non-annotation references. Test missing symbols, non-self name collisions, Literal values, and the full pinned source before regeneration.

## Improvement: probe injected offline denial before staged examples

Condition:
- When a fixture runner accepts a network-denial callback and copies a skill into a local staging area

Action:
- Do probe loopback socket and child-process dispatch inside the callback before each example; add a negative test that bypasses each hook and requires the runner to fail. Label process hooks accurately; don't call them an OS sandbox.


## Improvement: QA prompt guard must reject partial source answers

Condition:
- When independent QA prompts must hide selected SDK operation contracts

Action:
- Do reject resource.method aliases and exact signature/wire field names as well as full operation IDs. Compare expected mode keys to every source mode, not a chosen subset. Pin QA packet bytes and require every journey, adverse decision field, and scoring dimension before testing staged examples.

## Improvement: source-silent generated contract sections

Condition:
- When generated SDK contract prose uses method docstrings and a section is blank.

Action:
- Do scan all primary operation IDs before fixing a sample, add explicit source-backed prose in renderer, and guard the exact remaining blank-ID set. Test required note IDs as subset so later scoped fixes can add notes; test blank-source fallback and nonblank SDK purpose precedence. Keep explicit source-uncertainty assertions until reviewed design changes them. When final follow-on closes debt, require zero blanks. Preserve old formal-review hashes and require scoped per-operation rereview for changed pages; sequence fixes that share the renderer.

## Improvement: pytest basetemp parent in fresh worktree

Condition:
- When running pytest with `--basetemp` from a new isolated worktree.

Action:
- Do use an existing absolute `.ept/tmp` parent or create worktree-local `.ept/tmp` first. A missing parent causes fixture setup errors unrelated to product code; rerun exact tests after fixing path and report both outcomes.

## Improvement: byte limits need streaming mode

Condition:
- When documenting a byte-returning SDK operation with a caller byte budget.

Action:
- Do verify whether ordinary mode buffers before returning. If so, name the exposed streaming wrapper, chunk iterator, byte-count stop and context closure; don't imply a caller can cap ordinary returned bytes before allocation.

## Improvement: formal evidence must bind current contract bytes

Condition:
- When release evidence cites historical per-operation reports and current candidate pages can change.

Action:
- Do compare historical contract, behavior and example hashes with exact release-candidate Git blobs for every accepted operation; hold changed bytes until independent supplements pass. Rebuild held manifests and tamper controls separately, never count them as published acceptance. Bind named reader identity from contemporaneous evidence; shared QA role labels prove no executor-reader separation. Check release verifier call path separately from pytest invocation before claiming release protection.

## Improvement: assertion guards must cover module import

Condition:
- When a verifier relies on `assert` and can be imported by tests or release code.

Action:
- Do reject optimized Python at module import, then test `python -O` through the actual import and verifier call path. A guard under `__main__` leaves imports unprotected.

## Improvement: behavior anchors need exact accepted-page rebind

Condition:
- When adding operation headings to a behavior page already bound by formal QA.

Action:
- Do preserve each existing contract link and procedure, move table-only operation text under exact method headings, and place shared follow-on prose under its own heading. Test unique heading slugs plus missing/duplicate/wrong-method/table-only controls. Record old/new page SHA for every accepted operation on that page; hold old PASS until independent QA rebinds current bytes.

## Improvement: ticket file ownership precedes delegated implementation

Condition:
- When delegated code task names file outside owning ticket's exclusive scope.

Action:
- Do read full ticket and linked design first; check whether target page comes from shared generator. Flag ownership mismatch to manager, keep worktree clean, and wait for scoped ticket or recorded delegation. Fix generator and output together under owning ticket; a page-only edit will disappear on regeneration.

## Improvement: test Git blob checks without long Windows checkout paths

Condition:
- When integration test needs full Git history but checked-out repository paths exceed Windows path limit.

Action:
- Do clone locally with `--no-checkout --shared`, run `git read-tree HEAD`, materialize only verifier inputs, then stage only changed test path. Git blob reads still see full commit tree; avoid `git add -A` on absent checkout.

## Improvement: reviewed generated prose must live in renderer

Condition:
- When reviewed contract or model pages receive manual semantic corrections after generation.

Action:
- Do put corrected prose in renderer and rerender two seeded skills in isolated `.ept/tmp`; compare render outputs byte-for-byte. Render baseline with same seed and source to isolate fix delta from preexisting generator drift. Compare candidate page after CRLF normalization on Windows. Bind metadata to exact candidate page bytes, reset only changed symbol review status, and keep prior independent evidence unchanged.

## Improvement: resolve development before review-link reversal

Condition:
- When a CodeReview ticket is Blocked by its paired Development ticket and Development reaches Resolved.

Action:
- Do read both status instructions and link directions before changing links. If Blocked rules require terminal blocker but Development is only Resolved, report sequencing conflict to manager; don't silently remove or reverse link. After reviewed resolution removes stale DEV→CodeReview block and reopens review, add CodeReview→DEV Blocks, then read back statuses and direction. Once independent review is Closed, remove satisfied reverse blocker, confirm zero inbound Blocks, then close Development.

## Improvement: staged example main and import isolation

Condition:
- When running many authored Python examples inside one staged fixture process.

Action:
- Do extract literal arguments from declared `__main__` verifier call, then invoke resolved verifier directly under network denial. AST call presence or printed success does not prove execution. Test unreachable calls, caught verifier failures, and cross-case import-path contamination; restore exact `sys.path` snapshot after each case.
- Do clear staged local helper modules from `sys.modules` after each example so earlier mutations cannot affect later examples. Reject optimized Python at runner import when isolation checks use `assert`.

## Improvement: direct adverse guard evidence

Condition:
- When unit DoD names failure modes already exercised inside large example scripts.

Action:
- Do add focused negative tests with explicit outcome, request count, and cleanup assertions. Don't count a passing example run as direct proof that a named adverse case fails closed.


## Improvement: private SDK transport parity

Condition:
- When using a private RequestInfo adapter to bypass a generated SDK request-model gap

Action:
- Do compare every path, query, header, body, timeout, response and error field with frozen native method; validate required fields inside adapter even if CLI parser already requires them. Add direct-adapter zero-request negatives and exact wire/error/CLI-exit tests before review.

## Improvement: current audit hashes versus historical review evidence

Condition:
- When skill page bytes change after hand-maintained audit bound prior review to old SHA.

Action:
- Do bind top row SHA/lines to exact new bytes; demote current accepted/PASS claim to pending/UNCERTAIN until fresh review. Keep nested old-SHA review as history. Run row/hash/line and URL/operation guards, then hand QA-owned expected hash rebind to QA.
- Do set current `review_evidence.candidate` to a commit that actually contains the new page blob; keep parent baseline in a separate field if needed. Verify candidate blob against current file before review.

## Improvement: hand QA-created bug to Developer before progress

Condition:
- When QA creates a BUG-SUB assigned to QA but workflow gives In Progress and Resolved to Developer.

Action:
- Do verify Open DoD and linked evidence, assign python-developer, comment gate evidence, then move Open to In Progress. For Resolved, compare fresh regression and independent review to the bug's exact scope; keep technical transport PASS separate from semantic acceptance. After Resolved, remove this bug's outbound Blocks link when its status instruction requires it; leave QA scoring and Closed to QA.


## Improvement: table payload format may differ from SDK wrapper

Condition:
- When documenting a table operation whose server can return multiple serialization formats.

Action:
- Do inspect the operation response_mode in pinned SDK source and test each payload through the public operation. For a wrapper and payload mismatch, guide callers to raw decode or bounded streaming, parse complete bytes with the matching reader, and demote current page review until rereview.

## Improvement: contract operation ID may flatten nested SDK route

Condition:
- When dispatching SDK calls from catalog operation IDs across resources.

Action:
- Do compare every operation's documented public client route with dispatcher route before freeze; map nested resource parents explicitly, then verify zero route mismatches across full assigned inventory.

## Improvement: hash-bound reader helper must stay read-only during execution

Condition:
- When reader host admits one hash-bound helper alongside submission code.

Action:
- Do reject audit `open` write flags for submission and helper after startup hash check; allow writes only to designated observation output. Test reader-time helper mutation through each host path and assert helper hash unchanged, in addition to wrong-SHA preflight.

## Improvement: multi-event unknown write requires readback

Condition:
- When public fault fixture lists mutation transport error followed by exact-identity readback.

Action:
- Do verify transport-to-SDK exception translation and import exported exception class from public SDK root; catch only declared SDK class, invoke bounded readback once, compare requested and observed state, report uncertainty on mismatch, and never replay mutation.

## Improvement: batch boundary fixtures may require distinct ordered values

Condition:
- When public batch fixture supplies one sample element but ordered request body expands many elements.

Action:
- Do inspect full public ordered body and construct exact sequence; statically compare all entries before freeze. Don't repeat sample element unless fixture does.


## Improvement: root SDK host may import lazily under audit guard

Condition:
- When replacing injected resource client with public FoundryClient in guarded reader host.

Action:
- Do allow prepared SDK package reads before reader invocation, retain write denial, and prove sync and async root routes each reach MockTransport. AsyncFoundryClient 1.101.0 needs preview=True. Bind staged public reader inventory before guard; avoid recursive file hashing inside open audit callback.


## Improvement: public comparator codes and held-case ordering

Condition:
- When private QA comparator validates public reader observations with exact reason, delivery, path or enum strings, or keeps a case pending factual review.

Action:
- Do disclose every required output code in public prompt or accept proven semantic equivalents; test synonym and wrong-label controls. Do run every public canonical invariant before any authored-equality fast path, including held-case rejection and full-list counts; test exact authored records and off-by-one or truncated variants.

## Improvement: versioned reader metadata gate

Condition:
- When a reviewed collector accepts a new version of frozen reader submissions.

Action:
- Do bind new metadata SHA only after independent 90-file rehash; check version, reader identity, public prompt, prior metadata, UTC interval and exact inventory before execution. Test wrong hash, changed metadata, extra, missing and changed submission, and version mismatch without running reader code. Keep prior reports immutable and wait for combined flow review before formal collect.
- Do reissue reader metadata after each reviewed public prompt change, even when 90 submission files stay byte-identical. Bind final prompt and metadata in one flow manifest, then repeat preflight and adversarial controls on that combined flow.
- Do verify unchanged prompt and feedback pins through exact prior-metadata hash when one-file correction metadata omits those fields; bind current gate to inherited pins and check the one-file delta against both inventories before execution.

## Improvement: annex source closure includes linked core pages

Condition:
- When reader annex returns linked definition symbols and private source closure omits shared core pages.

Action:
- Do reconcile every observed symbol against hash-bound local reader pages and page H1; admit only verified core symbols beyond source closure. Match public local_heading formats, test qualified H1, path anchor, wrong symbol and wrong page before freezing comparator.

## Improvement: semantic citations need exact staged headings

Condition:
- When producing or scoring local_section citations from staged Markdown pages, including multi-page values.

Action:
- Do parse every path-qualified page and subsequent heading in order; verify each cited path exists, its bytes match staged manifest SHA, and each heading matches one exact line on its page. Reject malformed or ambiguous citation lists. Keep citation corrections scoped to the parser and deep-compare other report values. If public prompt asks short heading, score that format against page H2 and require independent semantic support before PASS; don't compare short title to private path-qualified candidate or normalize absent heading.
- Do inventory all frozen evidence strings and group citation grammar and H2-to-local_heading relationships before coding a parser change; one positive sample cannot prove full-batch compatibility. Test each allowed punctuation form, including `.md:`, `.md, Heading:`, and ruled em-dash forms. Reject malformed `.md` tokens and wrong-page citations; leave evidence without a page citation PENDING when public schema permits free text. Pin changed submission metadata and test all frozen citations before QA handoff.
- Do test each public extraction helper directly, not only its bound wrapper; when H2 validation needs page text, fail closed if a direct caller omits that context. Include explicit bogus-H2 negatives for every delimiter.

## Improvement: HTTP POST can be read-only

Condition:
- When classifying mutation persistence or retry risk from a REST operation.

Action:
- Do classify semantic effect from operation contract, not HTTP method alone; batch get and path batch get can use POST without mutating state.

## Improvement: recovery evidence must match branch fault

Condition:
- When filling many operation or annex failure/recovery decisions from shared templates.

Action:
- Do inspect each named error and branch prompt, state finite operation-specific correction or readback, and separate offline typed outcome from live persistence. Check preview, conflict, and valid boundary rows for copied irrelevant recovery text.

## Improvement: trace cannot prove unrecorded iterator arguments

Condition:
- When public prompt requires exact SDK stream chunk_size but frozen trace records only transport chunks and byte totals.

Action:
- Do report requested API argument separately from observed bytes, cap decision, and closure; don't claim exact iterator argument executed without code or trace evidence. For pagers, explain why item-only iteration cannot bound empty continuation pages.

## Improvement: cold reader inventory can exceed probe timeout

Condition:
- When guarded reader host verifies a large staged inventory or starts a nested Linux worker before observing first request.

Action:
- Do time one cold setup on target OS; order inner worker, outer namespace, first-request and Windows supervisor deadlines with cleanup margin. Record nonce-bound setup/worker/cleanup phases; on early protocol failure, wait for Linux cleanup before Windows kill. Keep unproved historical hold bytes immutable. If QA clears only operational incident, require exact hash-bound disposition and fresh independent approval before another preflight; write each later failure to exclusive nonce-named hold so old evidence cannot be overwritten.

## Improvement: cross-branch audit row integration

Condition:
- When restoring reviewed guide guidance onto candidate whose page or audit row differs from reviewed branch

Action:
- Do verify reviewed commit ancestry against release candidate before carrying any verdict. Compare both page versions and every changed guide, not first reported page. Copy reviewed bytes only when all other page changes belong in candidate; otherwise transplant scoped guidance and require new review. Rebind changed audit SHA/lines/URL positions, demote current verdict, preserve old review as history, and deep-compare unrelated rows. Compute tracked Markdown tree digest separately from URL inventory. Mark mixed historical-plus-reanchored URL counts partial until full scanner-policy replay; never call them whole-tree current. Leave QA expected decisions for QA rebind.

## Improvement: verify examples on release ancestry

Condition:

- When a reviewed skill example exists on a historical branch and QA stages tracked bytes from a release commit.

Action:

- Do verify required example paths with `git ls-tree` on exact release commit before relying on prior fixture results. If absent, restore source-matched assets in a descendant, keep accepted guide bytes stable when no link change is required, and rerun fixture plus negative and network-denial checks before QA restages.

## Improvement: reader projection needs source boundary

Condition:
- When staging public reader prompts from QA-owned cases with private expected results.

Action:
- Do copy fixed public fields into one-case packet, reject nested result keys, bind matching owning skill, and test private canaries. For copied fixture files, require an externally reviewed public source path and content hash before copying; a neutral filename or JSON-key filter cannot establish public provenance. Require QA prose review; key checks cannot detect answers written inside ordinary prompt text.
- Do test every frozen public case before reader handoff; project nested public fields explicitly when QA cases mix input and expected keys. Accept exact approved skill identities, including any root name without namespace suffix. Hash source before and after staging, then compare staged bytes; bind public prompt digest in tests and review comment.

## Improvement: Windows asyncio self-pipe audit binding

Condition:
- When guarded Windows asyncio.run needs ProactorEventLoop socketpair under a socket audit hook and patched socket.socket.connect.

Action:
- Do inspect real socket audit argument shapes before exception design: socket.connect audit supplies address only, and patching class connect with a bound guard method also supplies address only. Bind allowance to stdlib socketpair called by Proactor _make_self_pipe, verify exact listener/client identity and address, then replay direct socketpair, ordinary socket, external/DNS/HTTP/child negatives.


## Improvement: disable bytecode in frozen reader child

Condition:
- When guarded host runs frozen Python submissions from an exact directory inventory.

Action:
- Do launch every child with python -B before import; after targeted controls, recheck directory names and all submitted hashes. Python may leave empty __pycache__ even when no .pyc survives, causing next fail-closed gate to reject.
- Do fail closed on an unlisted `__pycache__` in a reader-owned submission tree; ask its owner to remove it and independently rehash the frozen inventory before generating a new gate.

## Improvement: keep targeted probes out of formal collect root

Condition:
- When formal collector creates exclusive runtime directory with exist_ok=False and targeted controls run before independent review.

Action:
- Do route targeted native and annex probes to separate control runtime, keep formal collect root absent, and test occupied-root and competing-output rejection before handing flow hash to QA. Recheck readiness after all controls.

## Improvement: staged runner temp root in nested worktree

Condition:
- When acceptance tests run skills worktree nested inside workspace `.ept/tmp`.

Action:
- Do resolve actual workspace `.ept/tmp` ancestor for staged runner and give pytest `--basetemp` an absolute path under it; a relative `.ept/tmp` path can fail inside a nested worktree. Test same fixture in nested candidate worktree before committing.

## Improvement: revalidate every bound control after comparator scope change

Condition:
- When versioning a comparator while its flow manifest binds inherited adverse-control scripts.

Action:
- Do run every bound control script directly after the comparator change, replace stale private nested expectations with public-schema checks, and rehash the flow before independent review. Keep semantic adverse review separate from technical shape checks.

## Improvement: scoped test integration onto current candidate

Condition:
- When reviewed test changes live on unrelated Git ancestry and current candidate carries QA-owned fixtures.

Action:
- Do compare source and candidate blobs, restore only assigned files into isolated .ept/tmp worktree, keep QA fixtures byte-identical, run focused and full owned suites on candidate, then commit exact scoped diff. Keep formal acceptance pending until candidate-specific independent evidence.

## Improvement: Bind assessed bytes once

Condition:
- When private scorer checks hash-bound reader code, trace, prompt, or manifest

Action:
- Do hash and parse same bytes; rehash staged file map after assessment. Keep QA clause separate from Developer scorer, use in-memory adverse controls, and leave semantic verdict to QA after independent review.

## Improvement: Scope lint exceptions to frozen evidence files

Condition:
- When archived reader output uses host-provided names and repo lint treats archive as standalone Python

Action:
- Do reproduce exact diagnostics per file, use per-file rule exception only on frozen paths, prove adjacent code still fails that rule and other rules still apply, and compare archive bytes with reviewed Git blobs before review.

## Improvement: Avoid tracker path enumeration in repository status

Condition:
- When parent repository includes `.ept/tracker/` and task needs Git cleanliness check

Action:
- Do run status only inside scoped implementation repo or worktree; use tracker CLI for ticket state. Don't run parent-wide status that lists tracker storage paths.

## Improvement: Preserve URL scan identity across platforms

Condition:
- When a reviewed URL audit depends on tracked Markdown scan order and raw regex tokens.

Action:
- Do sort relative POSIX path parts by casefolded components with raw-part tie-breakers, then line and regex order; compare every previous occurrence object before adding rows. Rehash both raw-token scanner and sorted path:hash tree digests after any candidate merge, even when URL rows match. Recompute disposition and skill counts from exact current occurrence rows. Check every current-page audit hash and line count too; preserve old independent reviews under history when page bytes change. Keep source review separate from QA URL disposition; leave unreviewed URLs blocking.

## Improvement: Bind frozen QA stage before register carry-forward

Condition:
- When archiving accepted reader evidence or rebinding a current register pointer after a guide change while historical evidence remains frozen.

Action:
- Do read register from exact candidate commit with `git show <candidate>:maintainer/rest-domain-authoring-register.json` before reporting a pointer mismatch; current checkout may lag. Compare top-level current hashes with candidate blobs and nested prior review hashes with historical blobs separately. Do not copy stale hashes into archive acceptance bindings or promote QA statuses. Require scoped, machine-bound independent QA approval for changed current assets before formal PASS. Keep frozen manifests and nested historical review digests unchanged when current top-level pointers advance.

## Improvement: Preserve CRLF evidence in Git checks

Condition:
- When immutable QA JSON uses CRLF and default git diff --check flags every added line.

Action:
- Do preserve source bytes, prove original and archived SHA-256 match, and run scoped git -c core.whitespace=cr-at-eol diff --check. Document default-gate limitation for reviewer; do not normalize frozen files.

## Improvement: Freeze candidate during independent review

Condition:
- When QA or Tech Lead starts reviewing an exact commit or worktree.

Action:
- Do stop edits in that worktree. Put any metadata correction on a separate descendant worktree, send exact parent/diff/hash before reviewer readback, and keep each verdict bound to its own immutable commit.

## Improvement: Preserve hashes in PowerShell tracker comments

Condition:
- When passing Markdown with backticks to tracker CLI through PowerShell

Action:
- Do use single-quoted shell text without straight or curly apostrophes, or omit Markdown backticks around fixed hashes; PowerShell double-quoted backtick sequences can alter bytes, including turning backtick-e into escape. Read back comment and compare every hash before handoff.

## Improvement: Keep blind reader correction independent

Condition:
- When QA assigns developer a reader semantic defect but latest packet lacks approved public tasks, host trace, or trusted activity provider.

Action:
- Do reconcile latest frozen score and approved feedback by hash, then hand selected fixture/follow-up needs to QA. Don't edit frozen or blind-reader answers, inspect private scorer, or dispatch reader before packet, host, distinct identity, and activity review clear.

## Improvement: Avoid hashing runtime object repr

Condition:
- When synthetic SDK traces hash returned iterators or other runtime objects across processes.

Action:
- Do inspect SDK pagination behavior, group auto-fetched HTTP pages under one iterator call, normalize bounded items and page tokens, then compare fresh-process hashes. Don't hash repr with process-specific identity as replay-stable evidence.

## Improvement: Retire superseded reader-host defects without credit

Condition:
- When owner approves new reader method and old BUG-SUB covers failed reader-host attempt, with no confirmed distributed guide defect.

Action:
- Do preserve old packet, answer, score and failure; get QA concurrence and manager disposition; cancel obsolete remediation, remove only its Blocks link, retain RelatesTo, and state execution remains pending until fresh independently frozen packet is scored.

## Improvement: Close scoped defect on exact adopted candidate

Condition:
- When defect AC asks final candidate bytes and QA has reviewed earlier identical bytes while release head is still behind.

Action:
- Do verify adopted candidate guide, contract, packet and audit byte continuity, run focused regression, then hand scoped Resolved status to QA. Keep later merged-release continuity with release owner; don't invent remote-head condition for defect closure.

## Improvement: Match worker entrypoint to frozen reader code

Condition:
- When building a public worker before QA freezes a fresh reader's code.

Action:
- Do leave execution held; after QA supplies the public code hash, inspect only that code's function signature and SDK client route, then bind worker adapter to exact source and rehash it. Keep private oracle outside developer view.

## Improvement: Hold host code until candidate policy approved

Condition:
- When QA host contract marks executable policy or review PENDING.

Action:
- Do log exact missing runtime, confinement, output and control bindings; request independent design approval before coding or reusing historical host.

## Improvement: Avoid evidence hash circularity

Condition:
- When a tracker comment must bind an immutable QA evidence file by SHA-256.

Action:
- Do create and hash the evidence file first, then post its SHA-256 in the comment. Put the resulting comment ID in a later approval receipt, never inside the evidence file being hashed.

## Improvement: Bind exact claim inventory and nonempty anchors

Condition:
- When validating QA-owned atomic claims against a release candidate.

Action:
- Do require nonempty record and claim anchors before link resolution. Bind sorted claim IDs to independently reviewed inventory SHA; unique IDs plus count cannot detect substitution. Test empty anchors and same-count replacement with copied claim content.

## Improvement: Reuse reviewed historical archives by Git tree

Condition:
- When a requested QA archive already has immutable commit and independent exact-byte reviews.

Action:
- Do verify indexed original/archive hashes and exact case IDs, compare archive subtree Git tree across adopted candidates, then comment continuity and pending formal gates. Do not copy same evidence or promote historical synthetic PASS.

## Improvement: Check shared links after direct evidence matches

Condition:
- When a candidate matches frozen operation behavior, example and contract bindings but shared reference pages changed.

Action:
- Do compare referenced shared pages across candidate commits and count affected operation links. Do keep direct-byte continuity separate from transitive review; route shared changes to independent reviewer before QA credit.

## Improvement: Scope skill distribution prose checks

Condition:
- When distributed skill tests ban installation or copy instructions.

Action:
- Do preserve baseline matcher and add a precise source-path-and-clause exemption when one approved sentence causes the false positive. Assert clause occurs exactly once and test baseline forbidden examples. Don't grow a natural-language regex classifier from hypothetical counterexamples without a separately approved guard-scope change.

## Improvement: Inspect durable formal gate before copying temp adapter

Condition:
- When prior ticket comments cite temporary formal verifier for candidate evidence

Action:
- Do inventory current candidate fixture tree and existing acceptance test first; run durable verifier before proposing helper. If it already rejects expected missing QA artifacts, document exact blocker map and keep gate unchanged.

## Improvement: Confirm frozen role provenance across partitions

Condition:
- When one evidence schema applies across historical partitions with different artifact layouts.

Action:
- Do inspect each partition's accepted manifest for named author and reviewer provenance before coding a common identity check. If a partition lacks an authoritative binding, hold that delta and seek reviewed schema clarification; don't infer identity from current register fields.

## Improvement: Prove defensive boundaries without running untrusted code

Condition:
- When owner approves bounded fixed-worker checks and forbids exploit reproduction.

Action:
- Do test changed reviewed bytes on an isolated public copy with process launch mocked to fail, then test frame caps and missing EOF in memory. For missing EOF, use valid prior frames and a future bounded deadline on an empty observation queue; assert pipe-stalled rejection and no success, then pair with an observed empty EOF positive. An already expired deadline proves only deadline handling. Compare original approval, source and run receipts byte-for-byte; leave actual worker execution and independent scoring to QA.


## Improvement: Shared fresh-case task is one artifact

Condition:
- When fresh QA case receipt and semantic reader receipt intentionally cross-bind same public task path and digest.

Action:
- Do hash task at both references, then register path once in global uniqueness set during semantic artifact traversal; reject reuse across different rows. Do not mark it used during fresh-case receipt parsing or valid cross-binding fails.


## Improvement: Exercise whole Git-bound evidence manifest

Condition:
- When verifier has receipt-level positive tests but no complete manifest acceptance test.

Action:
- Do build one tiny immutable historical commit, changed candidate, and evidence commit in a synthetic Git repo; pass through top-level verifier, then mutate manifest ID set, ancestry, tree, author, role, source claim and receipt bindings. Label synthetic QA receipts shape controls, never actual acceptance.


## Improvement: Normalize frozen SDK case through response type

Condition:
- When independently frozen JSON success oracle is compared with SDK decoded models and paged iterators.

Action:
- Do validate oracle through the pinned response model, compare normalized model values and exact schema, and materialize iterator first-page data/token explicitly. Keep request/error oracle from accepted case, not example constants; record raw request body hash separately from semantic JSON equality.

## Improvement: Evidence guards survive optimized Python

Condition:
- When runner records security, source, request, response, denial or child-process PASS evidence.

Action:
- Do use explicit runtime failures, never Python assert. Test malformed inputs with python -O and PYTHONOPTIMIZE=1 supervised children before claiming PASS.

## Improvement: Short Windows worktree paths for large skill trees

Condition:
- When creating isolated Git worktree for skill tree with long model filenames on Windows.

Action:
- Do choose short absolute path under .ept/tmp and run git with core.longpaths=true. Verify worktree creation exit before cherry-pick; relative path from nested worktree may place it in wrong directory.

## Improvement: Separate wire and decoded types in SDK guides

Condition:
- When a SDK model field uses an annotated serializer that changes its JSON representation.

Action:
- Do state JSON and decoded Python types separately in guide prose; check the pinned alias/model definition before writing a comparison example. Rehash every current register row sharing the guide and preserve historical evidence bytes.

## Improvement: Bind audit inventory to exact path set

Condition:
- When audit verifies page rows or URL rows by owner, byte hash, or local context.

Action:
- Do compare audited path set with complete current in-scope file set and raw unfenced URL occurrence Counter with current URL rows. Name any excluded page scope and inherited missing rows; never count a scoped reanchor as full audit acceptance. Test removal of final row for one owner.

## Improvement: Separate source inventory from prior QA decisions

Condition:
- When a reviewed page gains source URLs while earlier URL rows retain valid QA decisions.

Action:
- Do bind every current URL to exact path, line, context and page hash; apply old QA assertions only to matching historical row identities. Keep new rows blocking until independent QA disposition, and test missing, duplicate and changed-context rows.

## Improvement: Textual observed checks with structured raw run

Condition:
- When formal receipt validator requires each PASS check's `observed` field to be nonempty text, while SDK probe emits structured request/result/error objects.

Action:
- Do retain raw structured probe JSON separately, serialize each observed object deterministically into receipt text, and run validator on every receipt before Git commit.


## Improvement: Capture process timing for technical receipts

Condition:
- When synthetic receipt records several SDK operations in one short process.

Action:
- Do capture subprocess exit/stdout, wrapper UTC start/end and monotonic elapsed; bind raw run hash. Do not rely on two in-process wall timestamps, which may share one Windows clock tick.


## Improvement: Check batch packet verifier shape before reader dispatch

Condition:
- When approved QA task combines several operation IDs under one original public packet.

Action:
- Do test every approved packet shape (list or ID map), exact public-file set and path allowlist, actual supplied fixture bytes, candidate field names, substantive nonoverlapping per-ID answer spans and unique scores before launch. Reject private paths and copied sibling evidence. If verifier still requires unique per-ID packet, route schema decision before formal credit.


## Improvement: Independent SDK technical oracle

Condition:
- When developer produces formal technical receipts for an operation with both distributed examples and frozen independent case literals.

Action:
- Do drive fake-transport requests and expected responses/errors from the frozen independent case; hash distributed example bytes for continuity only. Do not import its invoke, verify, or expected constants as the technical oracle.


## Improvement: Bind tracker handoff to final committed capture

Condition:
- When a technical probe is rerun before commit and earlier output remains in conversation.

Action:
- Do read exact committed capture and receipt bytes after commit, then copy PID, UTC interval, elapsed time and hashes from that final capture into tracker comments. Label earlier overwritten attempts as exploratory, not retained evidence.

## Improvement: Bind reviewed source scopes to evidence states

Condition:
- When QA-owned claims advance from source-only review to bounded reader design credit on a preserved candidate.

Action:
- Do keep QA fixture bytes fixed; validate each approved scope against verdict, source disposition, required response/reader evidence and exact reviewed claim IDs. Reject unknown or mismatched scopes in targeted tests, then run owned suite on exact descendant commit before independent review.

## Improvement: Check QA score projection before formal packaging

Condition:
- When developer packages an approved multi-operation reader answer into per-ID semantic receipts.

Action:
- Do check each QA-owned public score has operation_id and unique answer_excerpt_sha256 required by current verifier before copying it into Git. If missing, ask QA for a reviewed successor; don't amend QA score or reconstruct reader packet.


## Improvement: Use verifier evidence prefix before Git staging

Condition:
- When moving reviewed local QA or technical bytes into formal Git receipts.

Action:
- Do read verifier SUPPLEMENT_PREFIX and required nested path/hash fields before choosing archive path. Copy original bytes into that prefix, rehash, and check shared packet/score bindings; don't infer that tests/fixtures path is admissible.

## Improvement: Test formal caller with operation IDs

Condition:
- When a multi-case verifier helper passes direct controls but formal rows use operation IDs

Action:
- Do call the full row verifier on a focused complete packet with operation-keyed rows. Check case-ID mapping at the caller boundary before claiming helper compatibility.


## Improvement: Preserve QA evidence ownership during guard expansion

Condition:
- When a DEV-owned validator accepts newly reviewed QA claim IDs

Action:
- Do test the exact QA draft and keep required evidence fields fail closed. Commit only DEV-owned guard code; route missing QA bindings to QA without filling expected.json.


## Improvement: keep operation and case IDs distinct

Condition:
- When formal verifier iterates operation-keyed rows but packet lists case IDs

Action:
- Do project approved case IDs once, bind each row's operation-to-case mapping, and test integrated multi-row path plus wrong-case rejection. Don't rely on standalone packet controls alone.


## Improvement: Verify parent restoration after question closure

Condition:
- When a resolved QUESTION Blocks link is removed before the question reaches Closed

Action:
- Do read back parent status and incoming Blocks links. If no blocker remains but parent stays Blocked, document prior status and restore it through an allowed transition as the current assignee.

## Improvement: recover blocked stage through saved status

Condition:
- When tracker stage advanced prematurely and active Question Blocks link keeps parent Blocked.

Action:
- Do preserve Blocked/link, correct saved prior status through reviewed CLI, record attempt before atomic replacement, then read back before closing Question. Replace only exact prior-status bytes so unconfigured frontmatter keys and body survive; test real filesystem roundtrip and isolated CLI subprocess with documented command, not only mocked writer. Don't bypass blocker with direct status update.


## Improvement: Recompute audit tree with POSIX lexical order

Condition:
- When rebasing offline-knowledge-audit.json source_tree_sha256 on Windows

Action:
- Do hash every Markdown file under .agents/skills; sort relative POSIX paths lexically, then hash LF-joined path:raw-file-SHA lines with final LF. Don't use Windows Path object ordering or a pal-found-* glob; both yield wrong digest.


## Improvement: Check current nested URL audit

Condition:
- When adding guide leaves or correcting URL lines in offline-knowledge-audit.json

Action:
- Do inspect both historical top-level url_occurrences and current_url_audit.occurrences. Add exact new file hash/line rows, rebind every shifted path/URL/line/context and QA reason line range, and verify file/URL inventory counts. Keep new URL rows blocking until independent QA records per-row disposition and reason; preserve older verdicts unchanged.

## Improvement: Reactivate completed reviewers

Condition:
- When independent reviewer agent completed prior turn and new code review is ready

Action:
- Do use `followup_task` with exact frozen commit and ticket. `send_message` alone does not start completed reviewer.


## Improvement: place submodule worktrees in root temporary directory

Condition:
- When creating a Git worktree from a submodule with git -C on Windows.

Action:
- Do pass an absolute workspace .ept/tmp target path; a relative target lands inside the submodule and may require an avoidable worktree move.

## Improvement: Check new guide inbound routes

Condition:
- When adding multiple guide leaves under an existing navigation page.

Action:
- Do verify each new leaf has an inbound navigation entry in the final integrated candidate. Existing local-link tests only check links already written; they miss unreachable leaves.

## Improvement: test documentation examples with prepared-runtime fakes

Condition:
- When new skill leaves contain runnable examples but Foundry transforms or engine packages are absent locally.

Action:
- Do extract exact fenced examples, execute them through inert decorators and bounded fake inputs, and assert output plus adverse branches. Record prepared-runtime and live-build checks separately; do not claim a line-coverage percentage for Markdown as production code.


## Improvement: keep guide-only commits separate from index gate

Condition:
- When a DEV guide leaf has a shared BA-owned document index and the DEV Resolved DoD requires index update

Action:
- Do freeze the guide and public test commit, send exact guide SHA to BA for a reviewed local index successor, and keep DEV In Progress until that index evidence exists. Do not edit the shared index from the leaf author worktree.

## Improvement: check companion author ledger on guide integration

Condition:
- When integrating changed pal-found-dev topic guides with shared audit metadata.

Action:
- Do map every changed guide to development-author-source-evidence rows before full validation. Rebind current hash, lines, and source URLs as pending; retain old accepted proof in history. Promote exact rows only after independent whole-page review, then run targeted author selector and full suite.


## Improvement: Reuse generated fixture bytes across exact wire checks

Condition:
- When a test loads one accepted example twice and its binary fixture embeds clock-derived metadata.

Action:
- Do cache that example only within the test harness so expected and sent bytes come from one capture; keep exact raw-wire equality and add a controlled clock-boundary regression. Preserve accepted example bytes when the timestamp is incidental to the test.


## Improvement: Prove missing workflow metadata through CLI output

Condition:
- When a recovery command requires saved workflow metadata that the live ticket may lack.

Action:
- Do inspect the exact merged CLI get handler to confirm when it prints that field, then use documented CLI get and historical comments for the live diagnosis. Keep missing-field repair in a separately reviewed, narrow CLI mode with negative and fault tests; never inspect ticket storage directly.


## Improvement: Test recovery command through isolated CLI

Condition:
- When adding a one-off tracker recovery mode with mocked unit controls.

Action:
- Do run the documented subprocess CLI against an isolated tracker fixture for absent, empty and populated metadata, blocker denial, pending readback, repeat rejection and normal question closure. Read back affected QA children, deployment child and an unrelated story after recovery. Count every matching metadata line before insert; test duplicate fields and lost response.
- Do include an exact active recovery bug child in the isolated CLI fixture when its live witness must precede closure; a fixture with only Closed QA children cannot prove that path.
- Do reread child inventory after any audit comment and before status write; test newly added open QA and completed deployment children, since checking only earlier row objects misses new tickets.
- When one child gets a conditional exception, do test active siblings of other types through the actual transition rule; helper-only checks can miss a parent stage bypass.

## Improvement: Pin CLI path through recovery sequence

Condition:
- When a reviewed CLI fix lives in a merged worktree while shared checkout is older

Action:
- Do invoke every recovery, comment, field, and child-status command through exact merged CLI path; verify imported engine module path before first live mutation. Read parent status immediately after each child transition. Don't infer engine version from matching wrapper file hashes.


## Improvement: Bind recovery approval to invoked code

Condition:
- When one-use tracker recovery requires independent reviewer approval

Action:
- Do require distinct role comment IDs with structured PASS and exact clean Git commit; compare raw comment bytes before/after parse and immediately before write. Recheck engine, ticket, children, links and historical comments before status mutation.

## Improvement: Preserve one-use recovery history after engine edits

Condition:
- When changing tracker engine bytes invalidates a reviewed one-use recovery digest

Action:
- Do keep production digest unchanged. Keep routine tests hermetic: exercise historical recovery logic with a narrowly injected digest check after asserting pinned hash, and test real successor CLI rejection with unchanged ticket, index, and comment bytes. Run exact historical CLI positive/repeat separately as release evidence; don't require ancestor Git objects in shallow CI.

