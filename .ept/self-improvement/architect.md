# Architect Improvement Memory

## Improvement: check inbound guide discovery after integration

Condition:
- When several reviewed guide leaves join one skill candidate

Action:
- Do verify each new leaf has an inbound link from distributed skill navigation, plus valid backlinks. Exact blob continuity and passing tests do not prove discoverability.

## Improvement: keep source overview claims narrow

Condition:
- When a requested overview page links to language-specific procedures

Action:
- Do bind only the overview's stated routing and helper claims to it. Require the linked runtime page or reviewed fixture for detailed failures such as no-tests-found.

## Improvement: Bind Windows document review to Git bytes

Condition:
- When reviewed Markdown commit checks out with CRLF on Windows

Action:
- Do hash `git show <commit>:<path>` for review identity; use CRLF-aware diff check. Don't substitute worktree hash for committed blob hash.

## Improvement: compare reviewed commit against parent

Condition:
- When QA validation script claims before/after scope after candidate commit

Action:
- Do inspect script's baseline ref. Compare immutable parent and candidate Git blobs; `HEAD` versus working tree after commit proves no delta.

## Improvement: review scoped transplant against its parent

Condition:
- When reviewed fixes are cherry-picked onto an older release pin

Action:
- Do inspect changed paths and metadata relative to that pin, then compare selected blobs with accepted main. Don't call unrelated main-only audit history a scoped candidate change.

## Improvement: review shared-page source deltas per operation

Condition:
- When one behavior page changes for several accepted operations

Action:
- Do compare historical/current register rows and exact Git bytes per operation. Check diff location and each receipt's claim IDs against its own SDK method and reviewer comment. Don't carry one method's new denial or execution claim into another method's receipt.

## Improvement: distinguish supplied bytes from archive index

Condition:
- When formal reader evidence contains a post-run packet index

Action:
- Do read the exact schema section before imposing a pre-run metadata-file rule. Verify retained task and complete skill bytes equal original supplied inputs, keep post-run index labeled as locator, and require fresh run only if a required supplied artifact is absent or the schema demands it. Keep formal approval separate.

## Improvement: verify staged reader root exists before dispatch

Condition:
- When predispatch packet binds archived skill bytes and allowlist read_roots

Action:
- Do verify archive file hashes against inventory and check allowlisted root materialized with those bytes before reader launch. Treat tar-only staging as packet-integrity PASS and dispatch HOLD; keep private fixture observations and formal receipts pending.

## Improvement: select formal operation rows by ID

Condition:
- When a historical QA report mixes operation rows with annex or probe rows

Action:
- Do filter exact operation case IDs before counting source and citation checks; verify expected ID set against bound archive index. Don't infer operation identity from row position.

## Improvement: keep URL discovery identity separate from meaning

Condition:
- When old audit URL count differs from new scanner output

Action:
- Do compare scope, fence rule, raw-token rule, duplicate handling, and tree-hash method before calling drift. Preserve historical token identity for inventory; mark new rows pending until QA reviews context. Don't turn regex count or source hash into semantic or reader PASS.
- Do replace host `Path` ordering with explicit casefolded relative POSIX path-component ordering when preserving Windows historical row order across Linux; test full path sequence and collision count. Keep URL row order separate from tree-hash order.

## Improvement: separate declared type from builder behavior

Condition:
- When guide adapts nested payload using both a type declaration and a generated builder

Action:
- Do verify each field claim against the exact route-specific type and builder. Don't carry an arbitrary-key or optional-field rule from a related published payload into a dev payload without route proof. State nested tuple and CNF shapes needed for offline adaptation.

## Improvement: keep candidate pre-review separate from formal code review

Condition:
- When a reviewed implementation is rebased onto a later candidate while its DEV ticket remains In Progress and CODEREVIEW stays New

Action:
- Do compare exact changed Git blobs with prior reviewed blobs, re-run candidate-bound focused controls, and record a scoped verdict on both tickets. Keep CODEREVIEW New until DEV reaches Resolved and final evidence meets its DoD; name any stale tests or remaining source and QA bindings.

## Improvement: review every flow-bound control before execution

Condition:
- When a frozen QA flow binds helper or control scripts from prior versions

Action:
- Do inspect every control script for filesystem writes before execution. Run write-capable controls only in an isolated copy outside canonical candidate, then verify canonical file inventory before verdict. Remove stale scripts from a new hash-bound flow only after current controls cover their security and inventory checks; keep prior flow immutable and require independent rereview.

## Improvement: trace rubric values through public guidance

Condition:
- When private scorer demands exact values absent from public prompt

Action:
- Do inspect linked reader-local guidance and given inputs before calling values hidden. Keep outcomes derivable from published rules; remove mandatory synthetic branches never prompted. Bind variable expected values to actual fixture inputs, not private literals.
- Do compare each private rubric template across all affected cases with public task, given inputs, output schema and linked local heading. If one blanket clause demands every declared error or all supported modes, check whether public task asks that cardinality; version all affected dimensions, not only sampled failures. Bind each PASS or FAIL reason to actual guarded request/result, with written answer tracked separately.
- Do separate technical return-schema checks from semantic lifecycle scoring. If frozen schema names only top-level keys, don't reject equivalent nested observations for private field names, codes, or extra evidence. Version/publish nested schema before demanding those fields from a fresh blind reader.
- Do test exact-list comparators with explicit omission, duplicate, escape and wrong-category negatives. If public output reports only hash count, verify source code and stage identity for actual hashing; don't invent a per-leaf return field or claim count alone proves hashing.

## Improvement: keep blind-reader oracle outside its process

Condition:
- When a reader host loads QA expected methods, wire hashes or response sequence before invoking submitted code

Action:
- Do inspect process and frame visibility, not only file permissions. Keep QA oracle in a separate coordinator and recompute request digests from received bytes. Treat EOF, exit, validated frame count and response writes as coordinator observations; worker result and closure remain self-report while submission shares its protocol process. For trusted result/closure, use a reviewed declarative plan executed by a separate trusted SDK runner and private fixture service, or seek owner-approved narrower claim. Keep QA-only probe PASS separate from reader credit, and label Python-audit containment as host-scoped.

## Improvement: reconcile closure units and continuation pages

Condition:
- When reader closure count differs from source inventory in split REST contracts

Action:
- Do compare qualified ID sets with matching symbol categories and exact operation consumers. Follow contract continuation links before model-only traversal; verify every linked target exists. Exclude shared core types consistently. For source carry-forward, bind each staged page hash, reviewed definition digest, pinned SDK source file hash, field rows and union alternatives. Keep source fidelity and reader semantic verdicts separate from set equality.
- Do, when reviewing an offline reader page plan, check whether empty page and next token are independent conditions. If reader stops on empty while token remains, mark result incomplete and compare against supplied pagination and completion guidance before calling a guide gap. Keep Python REST pagination evidence separate from TypeScript OSDK runtime claims.

## Improvement: gate raw source snapshots on approved retention

Condition:
- When source review requires retained official HTML bytes but project policy restricts new files to listed deliverables

Action:
- Do separate existing immutable Git blobs from new captures. Verify bytes, hash, canonical URL, version, exact claim and independent reviewer before reusing historical blobs. Treat temp extracts, URLs, excerpts and hashes without bytes as discovery only. Do request one precise Project Owner policy decision for new raw evidence files. If owner declines and proposes manifest-only retention, specify exact retrieval and byte-hash convention, require contemporaneous independent semantic review, and state hash cannot replay page or prove claim meaning. Keep source PASS pending until Tech Lead accepts method against current gate or BA/Architect revise contract with owner approval.
- Do group pending claims by exact requested URL plus effective request headers, representation and version. Reuse one transient full-body fetch across listed IDs only when two reviewers inspect and hash same bytes; retain claim-to-page IDs and metadata, not page bytes. Keep multi-page claims pending until every applicable page reviewed.

## Improvement: review Windows async guard paths separately

Condition:
- When a Windows asyncio fixture guard patches DNS and socket connect but async reader code needs a ProactorEventLoop

Action:
- Do inspect local event-loop and socketpair source before treating self-pipe denial as product failure. Precreate loop in trusted harness before guard only with reviewed equivalence and exact reader bytes; deny loop sock_connect/create_connection under guard, since numeric IP skips DNS and Proactor connect skips socket.socket.connect. Require same-process public and loopback negative controls plus fake-transport positive before QA verdict.

## Improvement: bind accepted contract bytes to candidate

Condition:
- When formal QA reports hash contract pages and release adapter reuses historical PASS rows

Action:
- Do compare each old contract path/hash with final candidate bytes; require one-to-one reviewed supplement and fresh case evidence for changed bytes. Keep old reports immutable and source review separate from reader acceptance.
- Do verify reviewed content commit is ancestor of candidate even when parallel reviewed branch has identical bytes. Compare formal manifest nested objects against exact verifier equality; strip review-only draft metadata before publication.
- Do name frozen content candidate as ancestor of evidence revision, never evidence commit containing its own hash. Git-bind nested packet, task, answer, score and claimed host input paths with SHA-256. If reader received full skill tree, require exact tree and inventory continuity candidate-to-evidence; don't infer per-case materiality from unlisted pages.
- Do compare frozen case asset hashes with immutable acceptance-era ledger, then current register pointers with candidate Git bytes. Compute exact changed accepted behavior/example IDs; require Git-bound, candidate-specific source, technical, reader and independent approval for every delta. Bind actual editor of each changed asset from reviewed Git/ticket evidence, not unchanged register author; require a source claim for each changed kind, including example-only. Test unapproved non-Build blob plus matching current pointer rejects. Keep historical PASS frozen; don't infer current acceptance from pointer equality.

## Improvement: verify reader projection before leak verdict

Condition:
- When private QA fixture stores expected results and runner projects reader input

Action:
- Do execute projector on every exact QA case and stage actual edge cases; check source, packet, and runner hashes. Inspect packet bytes and file-access boundary, and distinguish safe rejection from successful reader coverage before calling private fields a leak. Test neutral-name, non-JSON prepared files carrying synthetic private content; bind each caller-selected source to approved public path/hash, since basename filters and copy hashes do not prove publicity. Run pytest with an existing `.ept/tmp` basetemp path, including when tests use `tmp_path`.

## Improvement: use own tracker author on delegated review

Condition:
- When posting independent review to shared ticket from another role's delegation

Action:
- Do set CLI `--author` to own reviewer role; don't inherit parent agent's role. If misattributed, add own-role correction because CLI cannot change comment author. Bind review to selected candidate commit; don't treat unrelated shared-checkout movement as selected-candidate drift.

## Improvement: preflight mandatory closure fields before unlinking

Condition:
- When a resolved question requires a resolution field and parent unblock before closure

Action:
- Do compare Resolved instructions with current `type-info` fields and Closed DoD. If `resolution` field absent, don't attempt unsupported update. Verify answer comment, remove only the narrow Blocks link, then read parent status and all links. Link removal may leave parent Blocked; hand restoration to parent status owner unless explicitly delegated to restore its recorded prior status. Verify restored status and unrelated blockers before closing QUESTION.

## Improvement: process partial owner approval without inventing reviewer authorization

Condition:
- When owner approves reviewer roles and controls but reserves reviewer identity or source and execution authorization

Action:
- Do record approved scope and supersede stale partial-decision claims; retain blockers until actual question DoD is met. Distinguish approved reviewer roles from named independent reviewers, source-owner authority, revision-specific review and execution permission.
- Do distinguish later explicit local implementation and test authorization from still-unapproved remote actions; don't demand the same local authorization again. Check status ownership and recorded time before resolving.

## Improvement: review corrected source guidance in lifecycle order

Condition:
- When re-reviewing corrected branching guidance against mutable public documentation

Action:
- Do compare each claimed correction and the complete numbered lifecycle against current source; flag premature post-merge steps and assumed release paths. Hash exact candidate files, distinguish current observations from historical version evidence, and retain separate QA and provenance gates.
- Do inspect related checks and recovery sections for inherited universal claims; localized fixes and string-order tests can leave contradictory guidance elsewhere. Compare prior working-tree hashes only as Git objects if actually available; otherwise cite the recorded review and report the failed object lookup.
- Do compare rejection outcome across each configured review policy. A group approval can supersede one group member rejection when no-rejections is absent, while an explicit no-rejections rule blocks merge. If QA asks this counterfactual, verify local guide teaches it and private rubric does not demand unprompted individual requirements.

## Improvement: preserve user-required parent state when question resolution auto-restores

Condition:
- When a resolved QUESTION can auto-restore its blocked parent to a status the user forbids

Action:
- Do hold the QUESTION before resolution, document the automatic transition conflict and retain the blocker; don't rely on an auto-rule failing.

## Improvement: separate candidate recommendation from owner authority

Condition:
- When a scanner replacement prototype approaches a fixed exception expiry but implementation authority is absent

Action:
- Do record evidence limits, accountable owner, independent security and compatibility gates, and fail-closed expiry; create a linked blocking owner QUESTION without implying approval, CI proof, or human notification.
- Do treat candidate-preparation permission as partial: name proposed owner/reviewer roles as unconfirmed, request missing authority and control acceptance on existing QUESTION, and retain blockers until all DoD are met.

## Improvement: treat isolation candidates as conditional until provisioned controls are evidenced

Condition:
- When reviewing an offline reader boundary with unknown infrastructure or runtime availability

Action:
- Do compare candidate with indexed requirements and actual reader/descendant controls; distinguish cooperative guards and no-NIC guests from proven DNS, socket, loopback and filesystem denial. Request DevOps evidence through a blocking QUESTION; preserve prior status and avoid unapproved infrastructure changes or semantic runs.
- Do bind phased disclosure to separate allowlist hashes, reader identity, guest reset, new nonce and independent canaries per phase. Freeze blind answers before named inputs; don't transfer canary results across projections or sessions. Keep active QA blocker until observed proof exists.
- Do, after owner approves current-host tests because no VM exists, drop VM resource requirement but keep observed fixture DNS/socket/HTTP rejection and equivalent controls for every child/browser path used. State cooperative guard and shared-file limits; bind packet, reader identity, frozen outputs and independent scoring. Remove answered question Blocks links, then verify each target restores prior status before closing.
- Do test model-tool containment separately from a process jail: WSL mount/network canaries cannot revoke agent web/search/browser/MCP/outer exec. Require an orchestrator-enforced per-reader allowlist, exact jailed entrypoint, negative forbidden-tool and positive host-call canaries; if absent, route one owner decision for restricted service or approved contract revision and keep formal reader PASS blocked.
- Do, after owner approves an exact host-scoped exception, read its BA/SA/QA wording before imposing an in-jail agent launcher. If amendment accepts unobserved outer tools, treat host canaries as pre-dispatch process evidence, launch a fresh blind reader under the stated packet and conduct controls, and label outer activity unobserved. Never present canary PASS as reader execution or local-only proof; require separate scoring and independent review before gate credit.
- Do compare formal verifier field names and required values with current BA/SA/QA reader method. If legacy reader-observation fields require file/network denial but reader runs outside the process host, hold formal credit and route a versioned schema review or a genuinely host-contained reader. Never copy host-scoped canary PASS into reader-wide fields.

## Improvement History

## Improvement: for merge reviews, prove the non-taken side carries no unique content before accepting a resolve-all-to-one-side tree

Condition:

- When reviewing a merge commit whose tree equals ONE parent's tree exactly (resolve-all-to-integration/main style), especially when the two parents diverged (criss-cross bases)

Action:

- Do not stop at "tree equals tip = nothing dropped". That equality is only safe if the OTHER side carries no unique content. Verify with three git checks: (1) `git merge-base --is-ancestor <other-parent> <taken-parent>` and, when the other side is itself a merge, check BOTH its parents are ancestors; (2) `git diff --diff-filter=D <other-parent> <merge>` must be empty (taken side deletes no path the other side had); (3) `git merge-tree --write-tree <p1> <p2>` to enumerate true conflicts, then diff the auto-merge result vs the actual merge - only the resolved file(s) should differ, proving a faithful three-way merge. Also `git rev-list --left-right --count p1...p2` to size the divergence. Confirmed 2026-10-25 on CODEREVIEW-087 (DEV-085 merge cee3d98): tree == integration tip, main's only unique commit 716a85b had BOTH parents as integration ancestors, 0 deletions, merge-tree showed exactly 1 conflict (the gate file), auto-merge e7e84b0 differed from cee3d98 only in that file -> APPROVE. Also independently re-derive fix presence per commit (`--is-ancestor` for 65430e9/1ece38f/27b147f/d2ce40a) and re-run the gate suites rather than trusting the DEV ticket body.

## Improvement: PowerShell generic git plumbing - quote ^{tree}, never pipe object content for hashes

Condition:

- When running git plumbing in pwsh to compare trees or hash blobs/artifacts

Action:

- Do quote revision expressions containing `^{tree}`/`^{}`, e.g. `git rev-parse "cee3d98^{tree}"` - unquoted, PowerShell mangles `^{...}` into a `-encodedCommand` / `dAByAGUAZQA=` argument and the command fails. Do NOT compute artifact SHA256 by piping git output (e.g. `git show <sha>:<path> | Out-File; Get-FileHash`): the pipe injects a BOM/CRLF and yields a WRONG hash (saw 69817186 vs the true 90f95b40). Use binary-safe extraction instead - `cmd /c "git cat-file blob <blobsha> > %TEMP%\x"` then Get-FileHash, and cross-check `git cat-file -s <blobsha>` byte size against the worktree file size. Confirm `git rev-parse HEAD` matches the reviewed commit before trusting any worktree read.

## Improvement: verify per-part counts, not just totals, in doc deliverable reviews; totals-only gates can mask label swaps

Condition:

- When reviewing documentation deliverables (skill docs, indexes, reference parts) that advertise operation counts per section, and a gate test checks only the namespace total (e.g. "66 Foundry Admin API v2 operations")

Action:

- Do independently recount the actual documented records per part (count operation headings per resource client), not just the sum. A 15/23 vs 20/18 label swap preserves the total (66) and passes a totals-only gate while being factually wrong in the index and reference headers. Fix = three label edits (index table + each ref header line 3). Confirmed 2026-10-03 on CODEREVIEW-042: pal-found-admin op-count labels 15/23 swapped vs actual 20/18; defect sent to Correction; gate test test_summary_counts_match_frozen_register only checks the total line so it did not catch it. RE-REVIEW CONFIRMED 2026-10-12 (CODEREVIEW-042 Corrected -> Closed): on re-review, recount from the CURRENT workspace, not the implementer comment - `Select-String '^### '` per reference file gave 01=20, 02=18, 03=12, 04=16 (total 66) with the identity split 38=20+18 matching the frozen register, SKILL.md index lines 47-48 showed 20/18, and both reference headers had dropped their inline counts. Gate re-run: `pytest pal_found_cli_skills/tests/test_offline_skill_gate.py -q` -> 9 passed exit 0. The gate regex `(\d+)\s+Foundry` still matches only the FIRST per-file count line, so the harness remains totals-only - the implementer's "no action" residual gate-strengthening observation is valid, record it as a non-blocking follow-up rather than reopening the review.

## Improvement: codereview lifecycle is New->Open->Correction/Closed; AT-3 activation may not fire; rework = Correction status, not Resolved

Condition:

- When executing CODEREVIEW tickets whose linked DEV sub-task is already Resolved

Action:

- Do verify the actual `type-info codereview` + `workflow transitions codereview` before acting: the lifecycle is New -> Open -> Correction (rework, assignee=implementer) / Closed (approved); there is NO In Progress/Resolved for codereview, and Closed/Canceled/Rejected/Duplicated are terminal. AT-3 (linked_ticket_reaches_status Resolved -> Open) may NOT have auto-fired even when the DEV is Resolved - tickets can sit New+Blocked; perform the manual New->Open transition after verifying the DEV is Resolved and the block is clear. Approve = Open->Closed (post findings comment first). Rework = Open->Correction (assignee=implementer) and record the defect on BOTH the CODEREVIEW and the paired DEV sub-task comments so the implementer can fix and move Correction->Corrected for re-review. After approval, remove the DEV->CODEREVIEW Blocks link to unblock the DEV for closure. Confirmed 2026-10-03 on the FEATURE-012 batch (CODEREVIEW-041..055): 14 Closed + 1 Correction.
- Do (Corrected re-review path) first independently re-verify the correction in the CURRENT workspace with concrete file/line citations and an independent recount against the authoritative source, then post the re-review findings + decision comment, then remove the blocker link, then move Corrected -> Closed. Confirm the implementer's claimed counts by direct measurement, not by trusting the summary comment. Confirmed 2026-10-12 on CODEREVIEW-042 (fully re-verified the 20/18 admin labels, gate 9 passed, then link remove LINK-01210 -> Closed).
- Do (Blocked review activation) check specific ticket prerequisite and DEV Resolved instructions against generic Blocked terminal-only wording. If they conflict, use a workflow QUESTION and manager answer; do not close DEV to force activation. On QUESTION-219, manager accepted the DEV Resolved gate and CODEREVIEW-063 precedent: remove satisfied DEV->CODEREVIEW link, restore prior Open, add reverse CODEREVIEW->DEV Blocks, review independently, then close CODEREVIEW before developer removes reverse link and closes DEV. Verify auto-restoration; if link removal leaves parent Blocked, current assignee restores documented prior status manually. Do not set unsupported `resolution` field on a QUESTION; executable Closed DoD is answer plus parent restoration.

## Improvement: read the sibling deliverable's CURRENT content before approving a QUESTION, don't trust a prior snapshot

Condition:

- When an SA (or BA) cross-review/approval QUESTION (e.g. QUESTION-143 approval of BA-DES-012) is addressed to the architect and the sibling deliverable may have been updated after a shared PO change request

Action:

- Do re-read the sibling deliverable's current file (and its recent comments) before approving; another role may already have incorporated the shared requirement (e.g. the BA updated BA-DES-012 on 2026-10-01 with BR-D-012-07/AC-D-012-09 mirroring the approved install-requirement BR-011-08 before the SA reviewed it). Do not assume the file still matches an earlier session snapshot, and do not force the reviewer to re-add content that is already present. Also verify the QUESTION's actual blocker set (`link list` on the parent) rather than assuming which questions still hold it: a PO approval question (e.g. QUESTION-150) may exist without a Blocks link yet, so the parent can remain already-Blocked by the remaining active blocker (e.g. QUESTION-144). Confirmed 2026-10-01 on QUESTION-143: BA-DES-012 already carried the install-requirement; I approved after verifying install commands against pyproject.toml name + conda.recipe + tool README + lint, advanced Q-143 New->Open->In Progress->Resolved->Closed, removed Blocks link LINK-01065 keeping Question link LINK-01067; BA-DES-012 stayed Blocked by Q-144.

## Improvement: cross-review approval verifies claims against actual artifacts, not sibling docs

Condition:

- When performing a mandatory SA (or BA) cross-review approval of a sibling analysis deliverable (e.g. QUESTION approval of BA-ANA-012/SA-ANA-012), the deliverable's inventory tables and prose cite sizes/counts

Action:

- Do verify every checkable claim against the actual artifacts before approving: skill script line counts via Get-Content .Count, tool source parser registration (datasets 33 ops / ontologies 67 ops verified in build_parser/OPERATION_BY_RESOURCE), package install commands against pyproject.toml name + conda.recipe meta.yaml + tool README, and cross-check the sibling DESIGN doc (which may carry correct counts where the BA doc is stale). If the substance passes but a metric (e.g. inventory line counts) is stale, APPROVE with a named non-blocking data-accuracy finding recommending a refresh at next edit, and document the actual vs claimed values in the approval comment. Do not force-approve by skipping verification; do not block approval for illustrative metrics that change no AC or migration decision. Confirmed 2026-10-01 on QUESTION-145: BA-ANA-012 inventory claims datasets 467 / ontologies 442 / admin 26 / wrappers 10 lines, actual 526 / 503 / 33 / 14 (12 wrappers 14 each, audit/filesystem/functions 32/32/33); classification and 33/67 op supersets verified against tool source; SA-DES-011 already carries correct counts so downstream unaffected; approved with finding and Closed.

## Improvement: SA-DES close requires BA-DES terminal; verify actual DEV-STORYs, don't assume boundaries

Condition:

- When an SA design sub-task (sa_subtask_design) reaches Resolved and its Resolved->Closed DoD requires the BA-SUB (ba_subtask_design) in a terminal status and QUESTION approvals

Action:

- Do complete the design and advance Open->In Progress->Resolved with deliverables registered in `.ept/docs/document_index.md`, time reported (`--field time_spent_hours=...`, not `resolution`), and map the design to the BA-created DEV-STORYs by re-listing the parent FEATURE links (`link list <FEATURE>` reveals DEV-STORY-NNN IDs the BA created during BA-DES) instead of assuming story boundaries. If the BA-DES sibling is In Progress (not terminal), do NOT force-close the SA against the DoD: hold it Resolved and post a closure-dependency comment naming the unmet DoD criterion (BA-SUB terminal, approvals). Confirm no UX-DES sub-task exists before claiming that clause is N/A. Confirmed on SA-DES-011 2026-09-30: held Resolved because BA-DES-012 stayed In Progress; design mapped 1:1 to the three BA-created DEV-STORYs (038 16 wrappers, 039 datasets/ontologies migration, 040 distribution/onboarding); no QUESTION raised.

## Improvement: verify blocked-target unblock after resolving a QUESTION

Condition:

- When resolving a QUESTION whose Blocks link targets any Blocked ticket, including its parent, and tracker auto-rule AT-6 should return that target to prior status

Action:

- Do re-get blocked target and re-list Blocks links after Resolved transition and link removal. If target stays Blocked with no blocker, ask its current assignee to restore documented prior status manually; don't assume AT-6 fired. If Blocks link remains, remove it per QUESTION Resolved instructions when allowed. QUESTION-221 confirmed 2026-11-30: removed LINK-02270, yet parent BUG-053 stayed Blocked; QA assignee must restore prior Open. Verify actual statuses before transition. `question` has no `resolution` field; report `time_spent_hours`. Preserve QUESTION Resolved if parent restoration remains part of Closed DoD.

## Improvement: terminal parent still holds governance approval QUESTION links

Condition:

- When remediating a skipped workflow gate by attaching approval QUESTION sub-tasks to a parent sub-task that is already in a terminal status (e.g. ba_subtask_analysis/sa_subtask_analysis Closed)

Action:

- Do create the approval QUESTION (with `--parent`, `--addressed-to`, `--assignee`, `--priority High`) and add a Blocks link then a Question link from it to the parent. The auto-block rule (AT-4 child_blocker_created) will log a warning "Invalid status transition ... terminal status" and leave the terminal parent terminal, but the Blocks + Question links ARE still created (exit 0) for the governance/approval trail — that is the correct, expected outcome; don't treat the warning as a failure. Do NOT close anything and do NOT advance any DEV-STORY. Confirmed 2026-09-30 on FEATURE-011 remediation: QUESTION-145 (SA approval of BA-ANA-012, Blocks LINK-01069 / Question LINK-01070) attached to terminal-Closed BA-ANA-012; SA-DES-011 auto-blocked Resolved→Blocked by QUESTION-146/147; BA-DES-012 already Blocked.

Condition:

- When a QUESTION/DEVOPS ticket asks for the missing repository-publication/environment prerequisite and required evidence for a multi-repository split

Action:

- Do gather read-only evidence before answering: `.gitmodules` URLs vs submodule local remotes (`git -C <submodule> remote -v`), root `git remote -v`, and `git ls-remote <repo-url> HEAD` (exit code + HEAD SHA) for BOTH canonical and pre-split names; then cross-check the split manifest and cross-repository reference register deliverables (e.g. DEV-024, DEV-027) and their document_index entries. Answer pattern = publish/rename the remote repos to canonical names (owner access, external prerequisite) plus required evidence (ls-remote exit 0 for all canonical URLs, remote/.gitmodules alignment, fresh `clone --recurse-submodules` check, manifest updated). Confirmed 2026-08-15 on QUESTION-111: canonical `pal_found_cli*` URLs all 404 (exit 128) while pre-split `foundry_cli*` names reachable; DEV-024 manifest explicitly states remote publication was not performed.

## Improvement: story-title operation counts must be re-verified against the vendored SDK before grooming

Condition:

- When a DEV-STORY title or an ADR/SAD entry claims a namespace operation count (e.g. streams "17 operations") and grooming scope must be defined

Action:

- Do enumerate the leaf client methods from the vendored SDK source (`foundry_sdk/v2/<ns>/`), then cross-check the canonical env-var reference and metadata allow-list row counts. When all three concord on a different number than the title/ADR/SAD, correct the count in the scope comment and DESIGN deliverable (flagged as stale), rather than silently implementing the claimed number. Confirmed on DEV-STORY-016 2026-08-10: title/ADR-003/SAD-001 say 17, SDK exposes exactly 15 (Dataset 1, Stream 7, Subscriber 7); sql_queries stays 5 across all three sources. Confirmed again on DEV-STORY-017 2026-08-10: title/SAD-001 say 15, SDK exposes exactly 20 (Connection 7, FileImport 6, TableImport 6, VirtualTable 1) with env-ref and allow-list concordant at 20; DEV-STORY-018 media_sets 19 was confirmed accurate across all three sources. Confirmed a third time on DEV-STORY-019/020 2026-08-10: checkpoints "3" CONFIRMED (Record get/get_batch/search, env-ref 3, allow-list 3 all PERMITTED); data_health title/SAD-001 say 4, SDK exposes exactly 6 (Check 4: create/delete/get/replace + CheckReport 2: get/get_latest) with env-ref and allow-list concordant at 6 (3 PERMITTED / 3 BLOCKED). Confirmed a fourth time on DEV-STORY-021/022 2026-08-10: third_party_applications "9" CONFIRMED (ThirdPartyApplication 1 + Website 3 + Version 5; env-ref 9, allow-list 9 with 4 PERMITTED / 5 BLOCKED) and widgets "12" CONFIRMED (DevModeSettings 6 + Release 3 + Repository 2 + WidgetSet 1; env-ref 12, allow-list 12 with 5 PERMITTED / 7 BLOCKED) — run the full three-source validation even when the title is accurate, because the cross-check also yields the metadata-only policy and write set that the DESIGN deliverable needs. Confirmed a fifth time on DEV-STORY-023 2026-08-11 (knowledge-skill documentation story): for the 20-namespace overview table, use the test-asserted OP_SPECS counts for the 18 implemented namespaces (admin 66, aip_agents 15, audit 2, checkpoints 3, connectivity 20, data_health 6, datasets 33, filesystem 31, functions 7, language_models 2, media_sets 19, models 23, ontologies 67, orchestration 20, sql_queries 5, streams 15, third_party_applications 9, widgets 12) with geo and core explicitly documented at 0 public operations (SDK source has only errors.py + models.py, SAD-001 AA-3); total 355 concordant across SAD-001, ENV-REF-001, META-ALLOW-001. For a knowledge skill, record the widgets runtime drift (12 design vs 8 installed per QUESTION-043) as a known limitation in the content and DESIGN rather than correcting the count.

## Improvement: verify ticket ID when create output omits it

Condition:

- When a tracker `create` command's YAML output lacks the `ticket_id` field (e.g. codereview/devops create returned only `current_status` onwards)

Action:

- Do run `get <expected-ticket-id> --author <role>` to confirm the ticket exists and carries the expected fields (priority, assignee, parent, estimated_hours) before reporting success; confirmed on CODEREVIEW-015, DEVOPS-016 on 2026-08-10, and again on the DEV-STORY-017/018 sub-task batches 2026-08-10 (design/development/unittest/codereview/devops creates all omit `ticket_id`; testcase/testexec include it). NOTE 2026-08-11 (DEV-STORY-023 batch): all seven sub-task creates (design/development/unittest/codereview/testcase/testexec/devops) DID include `ticket_id` — the omission behavior is run/version-specific, so always read the actual output and only fall back to `get` verification when the id line is genuinely absent.

## Improvement: tracker CLI comment syntax

Condition:

- When adding a comment via `.ept/tools/tracker/tracker_cli.py`

Action:

- Do use documented `comment create` with `--subject`, `--text`, and `--author`; never invent `--text-file`. In Windows PowerShell, put multiline Markdown in a single-quoted here-string variable and pass that variable to `--text`. Don't put Markdown backticks or literal `\n` escapes inside a double-quoted body: PowerShell can turn `\r`, `\a`, `\e`, and backtick-prefixed hashes into control characters before the CLI receives them. Use `comment get` to read back hash-bearing comments; correct corruption with documented `comment update` before handoff. Keep long audit evidence in comments; `update --description-file` replaces the ticket body and is not an append path.

## Improvement: groom a DEV-STORY end-to-end in one handoff

Condition:

- When a dev_story ticket is in Analysis with its Analysis DoD met and the Grooming stage is next

Action:

- Do drive the full Grooming in one session: (1) validate `workflow transitions dev_story <status>` before each move; (2) create ALL grooming sub-tasks together (DESIGN required first, then DEV, UNITTEST, CODEREVIEW, TESTCASE, TESTEXEC, DEVOPS if applicable) with per-role assignees, `addressed_to`, `estimated_hours`, checked acceptance criteria in `--description-file` bodies, and parent DEV-STORY links (Contains + ParentChild; CODEREVIEW gets bidirectional RelatesTo to DEV plus a Blocks link so the review stays blocked until DEV Resolved); (3) produce the DESIGN deliverable under `.ept/docs/deliverables/architecture/DESIGN-<n>-<ns>-cli.md` mirroring DESIGN-012, register it in `.ept/docs/document_index.md`, keep markdown tables lint-clean (space-padded separators satisfy MD060); (4) walk DESIGN to Closed (New→Open→In Progress→Resolved→Closed) with evidence comments at each stage; (5) post "DESIGN sub-task created", "Execution plan", and "Grooming complete" (DoD checklist) comments; (6) transition to Development. Use one sibling story (e.g. DEV-STORY-008) as the field/title/body convention reference. Confirmed twice: DEV-STORY-013 and DEV-STORY-014 (batch 1 and 2, 2026-08-09).

## Improvement: new deliverable docs must match sibling lint conventions

Condition:

- When creating a new markdown deliverable that mirrors an existing sibling document (e.g. a new DESIGN-XXX doc)

Action:

- Do run `get_errors` on the new file before committing; MD060/table-column-style flags compact separator rows, so use space-padded separator rows (`| --- | --- |`) matching clean siblings, and confirm the sibling file itself passes lint before copying its table style. Also update `.ept/docs/document_index.md` (deliverable entry plus Last Updated and Major Change footer) and re-check lint on the index.

## Improvement: exhaust all ADRs before claiming a requirement is absent

Condition:

- When deciding an AC-vs-implementation conflict and justifying the decision with "the requirement is not in any upstream contract"

Action:

- Do grep/read ALL relevant ADRs (not just the SRS and the directly-named ADR) for the keyword before making the absence claim. ADRs cross-reference each other and a decision clause in a sibling ADR (e.g. ADR-005 §Consequences) can mandate the very behavior under dispute. List the ADRs actually consulted in the decision comment so the reviewer can verify coverage.

## Improvement: read link direction (source->target) before asserting who blocks whom

Condition:

- When a review or governance comment states that a ticket "is blocked by" a link, or reasons about whether a ticket can close

Action:

- Do read the `link list` columns literally: `source -> target` with the type. A row `DEV-085 -> CODEREVIEW-066 Blocks` means DEV-085 is the BLOCKER and CODEREVIEW-066 is blocked, the reverse of what the arrow-free phrasing suggests. Confirm the claimed state with `list --parent <parent>` and its `Blocked` column before writing the governance sentence. If the direction was stated wrong in an already-posted comment, post a CORRECTION comment (do not edit the original) naming the prior comment id and the corrected state. Confirmed 2026-10-25 on CODEREVIEW-087: initial note said DEV-085 was blocked by LINK-02038; it is the blocker, and DEV-085 showed Resolved/Blocked=No; corrected via comment 20261025-235354-@architect.

## Improvement: post a visible correction when a prior decision was wrong

Condition:

- When a prior decision comment is discovered to be based on incomplete research after the ticket has already transitioned to Resolved (and the workflow forbids reopening)

Action:

- Do post a new comment titled "CORRECTION: supersedes prior decision" that explicitly names the prior comment ID, states what was wrong, cites the missed evidence, and gives the revised decision. Do not silently leave the wrong decision standing and do not edit/hide the prior comment — transparency lets the requester and implementer trace the reasoning.

## Improvement: memory read before any user-facing update

Condition:

- When starting any architect task or user request, including cases where a higher-priority instruction first requires loading `.ept/agents/architect.md` or another local preflight file

Action:

- Do complete required local preflight reads in strict order before any acknowledgement, progress update, planning, skill announcement, repository/task read, or efficiency batching. If `.ept/agents/architect.md` must be loaded first, the first tool call may read only that file; the next single-purpose tool call must read `.ept/skills/self-improvement/SKILL.md` plus `.ept/self-improvement/architect.md`. Don't batch architect preflight with skill index, workflow docs, tracker context, or other repo reads. The first visible assistant text may appear only after both mandatory reads are complete. If you catch a preflight-order miss, recover at once with the missing memory read, state the gap plainly if needed, and keep all later actions within protocol.

## Improvement: ticket tracker boundary

Condition:

- When gathering ticket context under a workflow that requires `ticket-helper` or tracking-system CLI use

Action:

- Don't use `rg`, `Get-Content`, or other filesystem reads against `.ept/tracker`; use only the allowed ticket interface for ticket state, links, comments, and workflow data. If `ticket-helper` is required but no subagent tool is exposed, say the limitation before using the documented tracking CLI as the only available ticket interface.

## Improvement: tracker storage exclusion when searching helper docs

Condition:

- When searching repository docs for ticket-helper or workflow instructions and direct tracker storage access is forbidden

Action:

- Do use exact ripgrep excludes with no stray spaces, for example `rg "ticket-helper" .ept -g "!.ept/tracker/**"`. Don't trust a malformed glob like `-g '! .ept/tracker/**'`, because it can list tracker files and break the ticket-helper-only rule.

## Improvement: no callable ticket-helper tool

Condition:

- When workflow requires `ticket-helper` subagent but the current host exposes no callable subagent tool (note: availability varies by host — some expose `ticket-helper` as a real subagent, others do not)

Action:

- Do state tool gap, read `.ept/agents/ticket-helper.md`, then use only documented tracker CLI commands through that protocol; don't read or write `.ept/tracker` files directly. If the subagent IS exposed, delegate all get/list/comment/link/update/workflow calls to it and verify its reported normalization of undocumented command forms.

## Improvement: DEV-STORY AC body template source

Condition:

- When writing Given/When/Then AC + operation catalog + technical scope for a DEV-STORY body, and a brief names DEV-STORY-00X as the "reference pattern"

Action:

- Do GET both DEV-STORY-008 (functions) AND the named reference sibling's FULL body before copying any pattern. DEV-STORY-008 currently holds the canonical AC/catalog/scope template (operation-catalog table + numbered Given/When/Then AC + Related Documentation links + Technical Scope bullets). Some sibling bodies (DEV-STORY-009 admin) are still TODO placeholders because their ACs live in comments, not the body — don't copy those. Template the author. dev_story body order: Description -> Authoritative operation catalog table -> Acceptance Criteria (Given/When/Then, numbered) -> Related Documentation (concrete doc links) -> Technical Scope -> Notes.

## Improvement: enumerate SDK namespace operations via nested cached_property traversal

Condition:

- When enumerating operations for a foundry_sdk v2 namespace (DEV-STORY triage / New->Open DoD), the operation count must be authoritative

Action:

- Do cross-validate the count against THREE independent sources and state all three in the DoD comment: (1) SDK source `.ept/docs/customer_input/foundry-platform-python/foundry_sdk/v2/<ns>/` — read `<ns>/_client.py` for `@cached_property` sub-client accessors, then each sub-client `.py` for public methods; (2) canonical-env-var-reference.md namespace table rows; (3) metadata-allow-list.md namespace block rows. For nested clients (audit.Organization.LogFile, filesystem.Resource.Role), enumerate the leaf client methods only — the intermediate client has no ops itself. Flag `bytes`-returning methods (need BinaryDownloadHandler, tier-3 BLOCKED) and paged/`ResourceIterator`-returning methods (need PaginationHelper). Check FR-ATTR-4 scope to confirm whether attribution applies (audit/admin/filesystem are excluded). When placeholder ticket prose claims operations absent from all three sources, call out the conflict and replace that prose with the concordant SDK contract; don't open a clarification question when primary sources fully resolve it.

## Improvement: tracker update optional named fields use --field key=value

Condition:

- When setting a non-standard optional field on a ticket via `tracker_cli.py update` (e.g. release_notes, epic, feature_request)

Action:

- Do use `--field key=value` form; don't assume a `--<field-name>` flag exists. The documented `update` flags are limited to `--status`, `--assignee`, `--priority`, `--author`, `--description` plus `--field key=value` for any other named field. A `--release-notes` flag is NOT recognized and silently degrades; the release_notes field is required by the dev_story Analysis→Grooming DoD, so verify with a follow-up `get` that the field actually populated before transitioning.

## Improvement: serialize tracker writes

Condition:

- When creating or updating tracker links, comments, or ticket fields through the tracker CLI

Action:

- Do run write operations sequentially and verify the resulting ticket/link state after batches; don't parallelize tracker writes because ID allocation can race and silently drop or overwrite intended links. Refinement 2026-08-12 (SA-ANA-010): parallel `comment create` calls via separate ticket-helper subagent invocations each succeeded with distinct IDs (20260812-135354-architect, 20260812-135404-architect). The race risk applies to multiple writes inside one CLI process, not to one write per isolated subagent invocation. Keep one tracking operation per invocation; use hyphens in subjects and compact bodies (em-dash subjects caused a provider 400 on the BA-ANA-005 batch).

## Improvement: consult the workflow transition map before any status change

Condition:

- When a ticket update, auto-transition rule, or stakeholder instruction requires moving a ticket to a new status (including cases where an auto-transition rule like AT-x 'should have fired' but did not)

Action:

- Do call `tracker_cli.py workflow transitions <type> <status-name>` (via ticket-helper) — NO `get` prefix; `get` is only for ticket bodies — and only transition to a status in the returned allowed list. If the rule's intended target is not reachable, do NOT force an invalid transition; instead document the rule-handler / transition-map gap in a comment on the affected ticket, escalate to `workflow-mgr`, and leave the ticket in a non-terminal status. Cite the verbatim transition-map output as the refusal evidence so the reviewer can verify.
- Do re-`get` the ticket immediately before each planned follow-up transition: epic auto-transitions fire right after a manual status move when all EpicLink children are already terminal (confirmed on EPIC-007 2026-08-11: manual New→Open then AT-2 + AT-1×2 fired instantly, landing the epic in terminal Done before the planned Open→In Progress update; the transition call then failed exit 2 with 'Done is a terminal status'). A transition map validated earlier can go stale the moment auto-rules run, so verify actual current status rather than trusting the last known value.
- Do set the epic `resolution` field (`update --field resolution=Done`) BEFORE the manual In Progress→Resolved transition; the AT-1 Resolved→Done auto-transition then lands the epic in Done already carrying the resolution. Confirmed on the epic-closure batch 2026-08-11 (EPIC-005/006/008): all three were In Progress with all EpicLink DEV-STORYs Closed; each `update --status Resolved` exited 0 reporting pre-auto context `Resolved`, then the immediately-following `get` showed `Done` with `allowed_transitions: []` and `resolution: Done` present in Ticket Details — so the manual Resolved→Done step was skipped every time. When auto-rules can reach the target first, sequence: set resolution → post evidence comment → manual transition → re-get → skip redundant manual transition if terminal already landed.
- Confirmed a fourth time on EPIC-010 2026-09-30: epic stuck in Open with all 8 EpicLink DEV-STORYs already Closed; manual Open→In Progress exited 0 reporting `In Progress`, then the immediately-following `get` showed `Done` with `allowed_transitions: []` — AT-2 did not need to fire (stories already past Development) but AT-1×2 (In Progress→Resolved→Done) cascaded instantly; `resolution: Done` pre-set via `--field resolution=Done` carried into Done. Sequence confirmed again: pre-set resolution → manual Open→In Progress (the Architect-owned step) → re-get → terminal Done already landed, no further manual transitions needed.
- Confirmed a fifth time on EPIC-011 2026-10-01: epic already In Progress with all 3 EpicLink DEV-STORYs Closed (038/039/040); manual In Progress→Resolved exited 0 reporting pre-auto `Resolved`, then the immediately-following `get` showed `Done` with `allowed_transitions: []` and `resolution: Done` — AT-1 In Progress→Resolved→Done cascaded instantly; no manual Resolved→Done step was needed. Same sequence held: pre-set resolution → evidence comment → manual transition → re-get → skip redundant manual transition.

## Improvement: verify a reproduction claim by content hash before endorsing a cherry-pick; re-measure a "stronger" gate claim

Condition:

- When ruling on how to land reviewed commits from an integration branch (merge vs cherry-pick) and the ticket asserts (a) cherry-picking named fix commits reproduces the accepted artifacts, and (b) one side's quality gate is "strengthened" or "weaker"

Action:

- Do verify claim (a) by computing the accepted artifact's content hash for EACH candidate commit, not just the branch tip: `git show <fix>:<path>` piped to sha256. A fix commit's own content can differ from the branch tip and from the recorded accepted hash when a later commit (e.g. a distribution-prose cleanup) superseded it — then a cherry-pick lands a SUPERSEDED artifact and re-opens the bug even though the commit subject matches. If the accepted hash is reproducible only from the integration lineage, cherry-pick is impossible for that fix and the ruling must be merge (or cherry-pick the whole tail), documented with the per-ref hash table.
- Do verify claim (b) by diffing both gate blobs (`git diff <base> <side> -- <gate>`) and enumerating the banned patterns on each side. Do not trust the ticket's phrasing — the premise can be inverted: on QUESTION-195 the ticket called main's gate "strengthened", but the integration gate was a strict superset (banned an extra `examples/` dir and 8 suffixes vs 1), so the correct conflict resolution was the OPPOSITE side. Taking the "strengthened" side would have been a silent gate regression. Also check `git merge-base --all`: criss-cross histories yield TWO merge bases, and the stage-1 blob comes from one of them, so a single-merge-base assumption can misattribute the conflict.
- Do confirm the merge loses nothing by listing the merge-tree conflict set (`git merge-tree --write-tree <a> <b>` prints only conflicted paths) and re-measuring the gate on the merged tree blob. Confirmed 2026-10-25 on QUESTION-195 (skills repo): 65430e9 sha256 f648831f ≠ accepted 90f95b40 (produced by later 1ece38f); integration gate 9a82c8cf was the superset; merge-tree showed exactly one conflicted file; ruling = merge integration, resolve gate to integration side, publish/pin owned by DEV-STORY-070/DEVOPS-047, execution by python-developer/devops-engineer.

## Improvement: after a QUESTION reaches Resolved, manually restore the parent when AT-6 does not fire

Condition:

- When resolving a `question` whose Blocks link targets a parent ticket, and the parent's prior status is recorded (e.g. In Progress) but AT-6 (`this_ticket_reaches_status` on Resolved) does not restore it

Action:

- Do the Resolved-instruction sequence explicitly rather than relying on the auto-rule: (1) get the parent, (2) `link remove <blocks-link>` per the question Resolved instructions, (3) re-get the parent and list its links to confirm no blocking link remains, (4) read the parent's own blocker comment for the recorded prior status, (5) transition the parent back to that status, (6) post a comment on the parent recording the link change, the restore, and the next steps per the ruling. Confirmed 2026-10-25 on QUESTION-195: after Resolved, TASK-013 stayed Blocked with LINK-02034 present; removed it, then TASK-013 In Progress restored manually (comment 20261025-230551-@architect). The Question link (LINK-02035) stays for traceability; do not remove it.

## Improvement: epic Blocked status does not automatically block child story pre-Development transitions

Condition:

- When a parent epic is in Blocked status and a child DEV-STORY needs to advance through any pre-Development status (New → Open → Analysis → Grooming)

Action:

- Do check whether a formal `Blocks` link from the epic to the story exists. If no Blocks link exists, the epic's Blocked status does not block the story's transition. Document the epic anomaly in the triage comment and note that the epic/DEV-STORY-001..004 upstream dependency applies to the Development phase (implementation), not to New/Open/Analysis/Grooming (registration, triage, scope definition, decomposition). Re-evaluate the epic block only when the story approaches Development. This has now been confirmed for both New → Open (DEV-STORY-006 / EPIC-002) and Open → Analysis.

## Improvement: preserve safety bounds when exact metadata is unknowable

Condition:

- When a contract requires exact response metadata but the transport may omit it and learning it would cross a configured safety limit

Action:

- Do preserve the safety limit, expose exact values only when verified, and represent unknown values with nullable fields plus proven lower bounds. Don't consume an unbounded response or invent an exact value to satisfy wording.

## Improvement: pass explicit author to ticket-helper writes

Condition:

- When delegating tracker write ops to `ticket-helper`, including comments, updates, links, or ticket creation

Action:

- Do name explicit tracker actor in first delegation, usually current role such as `architect`. Don't rely on helper to infer `--author`; it will fail validation before running tracker CLI.

## Improvement: default checklist placeholder is not fatal when description has real AC

Condition:

- When a sub-task body has a generated `## Acceptance Criteria` TODO section but the `## Description` contains specific, actionable acceptance criteria

Action:

- Do treat the detailed Description criteria as usable scope evidence for triage if required workflow fields and links are valid. Don't block New -> Open solely because the placeholder checklist remains, but document this explicitly in the triage comment for implementer visibility.

## Improvement: spawn typed subagents without full-history fork

Condition:

- When spawning a specific subagent type such as `ticket-helper`

Action:

- Don't set `fork_context: true` with `agent_type`; this host rejects that combination. Do pass all needed context in the message and spawn isolated typed subagent.

## Improvement: prove tracing at outbound transport

Condition:

- When an acceptance criterion claims distributed trace propagation from logs or SDK context values

Action:

- Do distinguish correlation logging from outbound propagation. Trace SDK ContextVars through client construction to transport headers, require client creation and retries inside one trace scope, and test emitted headers. When SDK resolves headers during HTTP-client construction, verify scope entry precedes client creation and assert exact transport headers (`X-B3-TraceId`, `X-B3-SpanId`, `X-B3-Sampled`) with tracing both enabled and disabled. Don't treat scope-entry mocks or stderr fields as propagation proof, and don't claim W3C when contract supports only B3.

## Improvement: readiness authorization needs complete direct-source cross-check

Condition:

- When asked for DEV-STORY New-to-Open readiness and an early stop interrupts the required SDK, environment-variable, metadata, SRS, SAD, and ADR review

Action:

- Do return proven evidence as partial, name each unverified contract, and fail transition authorization. Don't infer ACL classes, target paths, or acceptance criteria from operation names alone.

## Improvement: source-only readiness handoff

Condition:

- When a manager requests one readiness package and explicitly forbids tracker access, file delivery, and subagents

Action:

- Do treat supplied ticket facts as fixed, verify technical claims from SDK and project documents only, and return the full catalog, contracts, acceptance criteria, replacement body, DoD comment, and verdict in one response. Don't invoke the normal ticket gate or mutate delivery files.

## Improvement: classify local destructive commands beside SDK operations

Condition:

- When a namespace story adds a local destructive command outside its authoritative SDK operation catalog, such as session cache purge

Action:

- Do keep the local command outside SDK operation counts, then cross-check access-control write verbs, operation-level env mapping, metadata-only behavior, and documentation. Require access control before filesystem mutation; don't let an unrecognized verb bypass read-only mode.

## Improvement: verify ACL semantics and transport mode independently of generated method names

Condition:

- When a generated SDK catalog includes POST reads, mutating verbs absent from `AccessControlGuard`, or decoded byte/TableResponse methods that also expose `with_streaming_response`

Action:

- Do classify access from operation semantics and approved policy, not HTTP verb alone: preserve read classification for search-style POSTs, and add missing mutating verbs such as `launch` or `promote_version` to the shared guard with full regressions. For content downloads, inspect the generated response mode and require `with_streaming_response` plus `BinaryDownloadHandler` when available; don't call the eager decoded method and then claim bounded response memory.

## Improvement: drive SA-ANA analysis sub-tasks end-to-end in one batch

Condition:

- When executing the analysis phase for a set of SA-ANA sub-tasks (sa_subtask_analysis, New) that have dependency QUESTIONS addressed to architect

Action:

- Do run the full lifecycle per sub-task in this order and keep it repeatable: (1) post the New→Open DoD evidence comment, then `update --status Open`; (2) post the architecture plan + Open→In Progress DoD comment (business requirements, acceptance criteria, plan, related docs, deliverables list), then `update --status In Progress`; (3) close the dependency QUESTION: verify parent mapping via `get` and check `list links` for a Blocks link first, post the answer comment, walk New→Open→In Progress, set `time_spent_hours=0.5`, then Resolved→Closed (skip `--field resolution` — the question type has NO resolution field and exits 2); (4) create the deliverable under `.ept/docs/deliverables/architecture/SA-ANA-<n>-architecture-analysis.md` (<300 lines, lint-clean), register it in document_index.md; (5) post the architecture approach + In Progress→Resolved DoD comment (14 criteria incl. time reported, affected services, implementation approach, technology stack, migration approach, BA-ANA In Progress+), set `time_spent_hours=1.0`, then `update --status Resolved`; (6) create the PO approval QUESTION under the sub-task addressed to project-owner WITHOUT a Blocks link so the parent stays Resolved. Confirmed on the full 8-sub-task batch SA-ANA-002..009 on 2026-08-12 (deliverables 85–95 lines each; all 8 dependency QUESTIONS-048..055 closed; approval QUESTIONS-056..063 created; all SA-ANA left at Resolved awaiting PO approval, not Closed, because BA-ANA counterparts are not yet terminal).

## Improvement: em-dash comment subjects under user mandate - honor, fall back on 400

Condition:

- When a user explicitly mandates a comment subject containing an em dash (e.g. "SA cross-review - BA-ANA-XXX (2026-08-12)") or a tracked deliverable pattern uses one

Action:

- Do use the mandated subject verbatim and keep the body compact; em-dash subjects succeeded 9/9 in the 2026-08-12 SA cross-review batch (BA-ANA-002..010) plus the SA-ANA-010 naming-update comment. Only on a provider 400 invalid_request_error retry once with hyphens in the subject.

## Improvement: after PO naming decisions land, sweep analysis deliverables and flag design-phase naming updates

Condition:

- When the PO confirms naming decisions (e.g. pal_found_ rename via QUESTION-072..075) after analysis deliverables were written with assumed or PROPOSED names

Action:

- Do update the owning SA-ANA deliverable mapping rows to CONFIRMED values (repos/package underscore pal_found_, entry-point and skill folder hyphen pal-found-), mark still-open rows (env vars, historical doc filenames), update migration/risks/coordination sections, post an update comment on the SA-ANA ticket, and include a per-ticket naming-impact note in the SA cross-review comments on the BA-ANA counterparts so the design phase picks them up. Don't approve silently or leave superseded proposals in the mapping table. Confirmed 2026-08-12: SA-ANA-010 rows 2,3,4,6,7,8,9,10 corrected; 9 cross-reviews on BA-ANA-002..010 all APPROVED with naming notes.

## Improvement: close SA-ANA / SA-DES sub-tasks Resolved-to-Closed after PO approval, matching BA counterpart by parent feature

Condition:

- When a batch of SA-ANA analysis or SA-DES design sub-tasks sits at Resolved with PO approval QUESTIONS closed and BA counterparts terminal (or being closed in the same coordinated batch), and the manager directs Resolved -> Closed

Action:

- Do follow per-ticket: get the SA sub-task (confirm Resolved, not Blocked; Closed is in allowed_transitions) -> get the BA counterpart and confirm terminal (if still Resolved mid-batch, note it is being closed in the same coordinated batch) -> comment create DoD evidence (author architect; subject "Resolved-to-Closed DoD evidence - SA-ANA-00X" / "SA-DES-00X"; body cites not blocked, no dependents blocked, BA-SUB/UX-SUB N/A, BA counterpart status verified via get, approval QUESTION Closed verified via list, deliverable finalized) -> update --status Closed --author architect -> verify get shows Closed with allowed_transitions []. Batch efficiencies that are compliant: match the BA counterpart by PARENT FEATURE, not by number (BA/SA IDs can be shifted across features: SA-DES-003<->BA-DES-004 on FEATURE-003, SA-DES-004<->BA-DES-005 on FEATURE-004); verify all approval QUESTIONS with ONE `list --status Closed --type question`; run `workflow transitions sa_subtask_analysis Resolved` / `sa_subtask_design Resolved` ONCE and reuse for the whole batch (skill sanctions run-or-reuse); run up to two ticket-helper operations in parallel (1 op per invocation). Expect occasional transient KeyboardInterrupt on update/get and stale terminal output when terminals are shared with parallel agents; retry the exact command once per stored rule. Confirmed 2026-08-12 on the full 9-sub-task batch SA-ANA-002..010 (all exit 0; approval QUESTIONS-056..063 and QUESTION-077 Closed; BA-ANA-002..010 all Closed) and 2026-08-13 on the full 9-sub-task batch SA-DES-002..010 (all exit 0; approval QUESTIONS-087, 088, 090..096 Closed, QUESTION-089 Duplicated; BA-DES-002..011 Resolved mid-batch being closed in parallel by BA; SA-DES-009 update needed one stale-output retry).

## Improvement: create after post-persist abnormal exit duplicates - treat emitted ticket_id as authoritative

Condition:

- When a tracker `create` process exits abnormally (KeyboardInterrupt / Ctrl+C, e.g. Windows STATUS_CONTROL_C_EXIT) AFTER printing the full success YAML that includes `ticket_id`

Action:

- Do NOT retry. The ticket was already persisted; retrying the exact command creates a second identical ticket (confirmed 2026-08-13: SA-DES-004 approval create aborted after persist with exit 1, retry created a duplicate pair QUESTION-089 + QUESTION-090). Treat the emitted `ticket_id` as authoritative proof of success, report the abnormal exit code with that explanation, and verify existence only via a read-only `list`/`get` if needed. If a duplicate still exists, clean it up: mark the non-canonical one `Duplicated` with a RelatesTo link to the canonical ticket plus a reason comment (confirmed: RelatesTo LINK-00760 QUESTION-089->QUESTION-090, comment 20260813-124407-architect, QUESTION-089 Duplicated). This extends the existing 'verify ticket ID when create output omits it' improvement: output WITH ticket_id + abnormal exit = exists, no retry; output WITHOUT ticket_id + clean exit = get to verify.

## Improvement: verify stale QA evidence by re-running the exact recorded command, then categorize findings into canonical scope

Condition:

- When a QUESTION ticket claims a QA/CI failure (e.g. N failed launcher probes, `git diff --check` whitespace) and asks whether the finding is in canonical scope for a rename/migration story

Action:

- Do re-run the exact recorded command(s) on the current tree before accepting or dismissing the claim. Same command now exit 0 => recorded failure was a stale mid-migration artifact, not reproducible; say so with the numbers. Then categorize: canonical launcher probes are the renamed scripts under `.agents/skills/pal-found-*/scripts/pal_found_*_cli.py` (18), NOT the legacy `.claude/skills` paths (pointer-only dir, enforced by `test_legacy_skill_path_is_pointer_only`); cite BA-ANA-010/SA-ANA-010 mapping ND-010-01..04, SA-DES-010, DEV-XXX-rename-migration.md, plus enforcing tests (`test_rename_migration.py`, `test_skill_tree_migration.py`). For `git diff --check` findings, group flagged files into tracker internals `.ept/tracker/**` (generated by tracker CLI, never hand-edited, out of scope/accepted, exclude from gate) vs project-owned migration-touched files (in scope, required trivial trailing-whitespace fix). Accepted evidence for the QA gate: migration tests green, full gates (ruff/mypy/compileall/pytest >=80% coverage) exit 0, all 18 renamed entry-point smoke probes, tied to final commit + final namespace. Confirmed 2026-08-14 on QUESTION-129/130: recorded 1101 passed/16 failed in `.claude/skills/pal-found-*` probes; exact re-run gave 1127 passed/0 failed/86.40%; previously erroring datasets/ontologies files 250 passed; migration tests 7/7; `git diff --check` exit 2 with 10 project-owned + 29 tracker files flagged, zero in src/, tests/, .agents/skills/, .ept/docs/.

## Improvement: consolidate multi-story feature closure in durable release evidence

Condition:

- When a feature's acceptance evidence is split across implementation and deployment stories, and live repository heads have advanced beyond the last recorded audit

Action:

- Do re-verify the current public heads, exact gitlinks, anonymous recursive clone, redirects, ownership guards, destination CI, and retained history. Add one feature-level acceptance matrix to the release manifest and refresh the reference register's current pins. Keep historical baselines intact and distinguish them from the closure-audit baseline. When tracker access is forbidden, use supplied workflow status only in the closure recommendation and derive technical approval solely from canonical documents and public repository evidence.

## Improvement: EPIC-011 AT-2 window gap confirmed third time (2026-10-01)

Condition:

- When an epic sits Open with all linked dev_stories already past Development (in QA), and the AT-2 auto-rule (Open to In Progress on first EpicLink story entering Development) did not fire

Action:

- Do validate readiness (`workflow status epic Open`, `workflow transitions epic Open`, `link list <EPIC>` for EpicLink stories, `get` each story to confirm QA), then execute the Architect-owned manual `update <EPIC> --status "In Progress" --author architect` transition, post a short evidence comment via `comment create` (the first comment create right after the status update can return no output and silently fail - verify with `comment list` and retry once), and do NOT advance to Resolved/Done while stories are non-terminal. Confirmed 2026-10-01 on EPIC-011: DEV-STORY-038/039/040 all QA, transition executed, evidence comment 20261001-145956-architect.

## Improvement: preserve parent blocker across answered questions

Condition:

- When a QUESTION answer settles interpretation but the parent still has unmet acceptance evidence, or another active QUESTION blocks the same parent

Action:

- Do create a distinct, precise replacement QUESTION and verify its Blocks link before resolving the answered question. Remove the old link, verify parent remains Blocked, and record prior status. Retain the answered QUESTION at Resolved if Closed DoD requires parent restoration; close only after all blockers clear. Confirmed on QUESTION-154/152 and QUESTION-232/233.

## Improvement: re-read current counterpart closure DoD after workflow corrections

Condition:

- When BA-ANA and SA-ANA counterparts approach Resolved-to-Closed after a workflow-rule change

Action:

- Do read `get` and `type-info` for both types immediately before transitions. Check exact counterpart status language, approvals, and Blocks links. The 2026-10-03 correction changed the gate from counterpart terminal, then exact Resolved, to counterpart Resolved or Closed; SA-ANA-013 closed after BA-ANA-013 was Closed. Don't rely on the older mutual-dependency note elsewhere in this memory when the current CLI DoD differs.

## Improvement: clean tracker ticket scaffold before review

Condition:

- When creating any ticket with a supplied description through tracker CLI

Action:

- Do `get` immediately; if generated TODO scaffold follows supplied text, replace body with documented `update --description` or `--description-file` before Open or assignment. Verify final body with `get`. Check auto-assigned creator and change to execution owner after New-to-Open DoD.

## Improvement: check Windows CRLF index diff correctly

Condition:

- When `git diff --check` flags every changed line of the shared CRLF document index as trailing whitespace on Windows

Action:

- Do run `git -c core.whitespace=cr-at-eol diff --check` on touched paths; keep existing line endings. Don't rewrite the whole shared index to silence false positives.

## Improvement: check operation page before approving API limits

Condition:

- When a general API guide states an endpoint-specific limit or behavior

Action:

- Do compare claim with exact frozen SDK method and current official operation page. If versions conflict, separate client arguments from server behavior; require explicit version/input for repeatable workflows, keep live outcome pending, and route guide versus CLI changes to their owners. Correct guide/example and check source matrix before approval.

## Improvement: test authored example with invalid typed input before review approval

Condition:

- When a skill shows runnable transform code and claims an output schema or validation step

Action:

- Do run the actual authored asset with valid, null, missing-column, string, Boolean, complex, and supported decimal values; inspect what reaches the output write. Check both input and aggregate type guards and compare inline guide code with the runnable asset. Re-run the original failing test after correction before approving.
## Improvement: judge async stream consumption by behavior

Condition:
- When private semantic rubric requires one iterator syntax but public task asks for first-chunk interruption

Action:
- Do compare frozen SDK iterator/context contract, assessor code and submitted trace. Accept equivalent `anext` or `async for` first-item use when only one chunk read and response closed; keep unprompted cancellation/decode branches out of score until publicly tasked. Don't turn targeted host PASS into formal semantic PASS.

## Improvement: resolve workitem parent-status mismatch before amendment transition

Condition:
- When WORK child under FEATURE needs design amendment but Open-to-In Progress DoD says parent Task Open

Action:
- Do record FEATURE hierarchy and prior WORK precedent, draft contract in ticket comment, and ask workflow owner through one blocking QUESTION covering related WORK tickets. Don't transition or edit approved design until applicable DoD route confirmed.

## Improvement: scope missing-file recovery to public inventory

Condition:
- When private scorer faults reader for absent unlinked file in frozen public tree

Action:
- Do inspect public task for expected file inventory and adverse fixture. If neither names unlinked file, don't score hypothetical omission as reader failure. Check actual stage link coverage and execute linked missing-file control; keep structural completeness and unrelated semantic failures separate.

## Improvement: merge sibling design drafts without losing approval history

Condition:
- When approved BA, SA and QA amendments land from sibling branches on shared design/index pages

Action:
- Do reconcile each branch's scope and approval history in isolated worktree; check criterion ID uniqueness, cross-doc references and index target existence before commit. After owner approval, sweep BA, SA, QA and index for stale proposal/pending-owner language; bind approved bytes and narrow status deltas separately, then seek fresh peer review before ticket closure. Keep current QA status accurate without granting aggregate gate credit. Verify parent SHAs, changed paths, hashes and clean CRLF-aware diff. Compare parallel topic branches before publication; choose one reviewed lineage. Don't copy one index entry over another's new scope.

## Improvement: classify late remediation before adding story

Condition:
- When QA finds missing evidence after Feature design and story Grooming closed

Action:
- Do compare defect with existing story outcome and QA handoff first. If existing scope covers it, use BUG-SUB under owning story with regression test, independent review and QA verification; keep closed DEV and CODEREVIEW archived. If work adds scope, request explicit owner route before late story or implementation children.

## Improvement: bind reader telemetry to actual session

Condition:
- When offline reader acceptance requires trusted activity across outer agent tools

Action:
- Do verify provider exports pre-dispatch inventory and native activity for every available channel, bound to same reader, session, packet and host policy. Treat process canaries and JSON events from another launcher as separate evidence. If provider absent, hold dispatch and request explicit owner route before changing approved acceptance.

## Improvement: keep draft route separate from acceptance approval

Condition:
- When Project Owner selects a route that authorizes drafting a weaker acceptance method

Action:
- Do label new BA/SA/QA text provisional, preserve current approved method, bind exact residual and candidate hashes, then seek independent review and a separate owner approval before reader dispatch or gate credit. Compare prompt prohibitions and failure predicates across BA, SA and QA, including reader admissions when telemetry is absent. Don't treat route choice or process preflight as acceptance.
- Do scope any later extension of a single-packet variance by named reader packet and case-specific semantic, fixture and negative controls. Preserve closed results and the prior method for every unapproved packet; don't carry one packet's host-scoped PASS into another case or aggregate gate.
- Do, when an explicit AC demands a test the owner now forbids, keep AC unmet. Map fixed defensive controls and benign observations to a scoped replacement with residual arbitrary-code risk, obtain QA exact-wording review, then seek separate owner approval before changing AC or closing. Don't relabel safe canaries as the prohibited test.

## Improvement: read back isolated commit before reviewer handoff

Condition:
- When sending candidate commit ID from isolated repo to peer reviewers

Action:
- Do run git rev-parse HEAD in exact isolated repo and send that full SHA with repo path and file hashes. Don't transcribe SHA from memory or assume parent repo can resolve isolated object.

## Improvement: freeze all verifier inputs before release anchor

Condition:
- When release verifier permits ledger commits after candidate freeze

Action:
- Do inspect exact frozen path tuple in verifier; integrate reviewed skill/source, QA fixtures and contract register before naming candidate SHA. Keep ledger reanchors after freeze only if exempt paths and unchanged input diff prove it. Re-freeze and rereview affected cases after any frozen input change.

## Improvement: bind scanner subprocess target and service

Condition:
- When wrapper reconciles scanner JSON with current installed Python inventory

Action:
- Do inspect exact scanner version for environment overrides of target interpreter and vulnerability service. Pin or reject overrides, test wrong-interpreter and wrong-service negatives, then require fresh normal-run graph and advisory proof. Preserve prior scanner policy bytes until graph proof supports retirement. Don't treat matching package names and versions as proof scanner used same interpreter or service.

## Improvement: bind every reader dispatch gate ancestor

Condition:
- When final reader gate supersedes earlier HOLD gates or a reviewed false-state draft

Action:
- Do rehash and name every false-state ancestor, bind reviewed supersession order, exact public prompt and reviewer refs, and live distinct reader/scorer IDs. Recheck ticket blockers, all input hashes and absent answer immediately before handoff. Inspect runner entrypoint: it must execute the fresh reader under the exact reviewed policy, not only host canaries. Don't infer dispatch from passed canary metadata, another packet's handoff or completed agent reservation.
- Do, for a retry or formal packet reusing a shared skill snapshot, require staged public root, allowed output path and named fresh reader before isolation PASS. Verify every allowlist read root and task path exists or has a reviewed, hash-bound trusted extraction; a matching tar alone does not make an absent extracted root readable. Verify manifest path/SHA rows, candidate Git blobs, public-only inventory, private and prior-attempt separation, absent output, and fresh identity at launch. For formal denial claims, bind actual same-policy positive reads and negative file/network/process observations before PASS. Keep packet PASS separate from reader or case credit.

## Improvement: review access prerequisites by mode

Condition:
- When official guidance presents a legacy approval flow and a beta scoped-token alternative on the same page

Action:
- Do test each universal local prerequisite and QA atomic claim against both modes. Keep beta availability and user permissions explicit; bind correction to exact candidate and fixture hashes before source credit.

## Improvement: align dimension summary with atomic claim scope

Condition:
- When QA narrows a source-derived atomic claim after independent review

Action:
- Do reread its parent dimension expected assertion for the same condition. Check synthetic/recorded facts against the public prompt and separate planned checks from observed tenant results. Keep both PENDING until broad summary no longer overstates source or outcome, even if focused guard tests pass.

## Improvement: keep historical review hashes on original candidate

Condition:
- When QA carries historical source, guide, or reader evidence to new candidate

Action:
- Do compare old/new per-operation register rows, cited Git asset hashes and shared transitive dependencies; rehash retained logs and keep historical review commit paired with its bytes. If one shared guide changes, classify its fact against every linked operation and record bounded source carry per ID. Record changed rows for fresh QA; don't relabel old review with new bytes or promote from provenance continuity alone.

## Improvement: review CI diagnostic output as public data

Condition:
- When a CI fix adds exception detail from installed metadata, paths, or environment state

Action:
- Do trace exception through stderr to pull request logs. Check each field for arbitrary path components or secret-like values; keep fail-closed behavior while using bounded location classes or reviewed relative paths. Test outside-root and sensitive-looking paths before approving publication.

## Improvement: check exhaustive API lists against all supported categories

Condition:
- When guide says runtime APIs comprise a list but official source splits support across namespaces, individual endpoints, and special requests

Action:
- Do compare every source category against list. Flag omitted supported categories as semantic defect; bind exact guide/source bytes. Keep scoped defect closure separate from whole-page verdict.

## Improvement: reconcile input labels with invocation checks

Condition:
- When operation guide calls a CLI flag optional but its preconditions or dispatch requires it

Action:
- Do compare input table, shared input guide, SDK signature and CLI validation. Mark effective requiredness in each operation record; don't accept parser optionality as usable call optionality.

## Improvement: keep adapter smoke separate from reader dispatch

Condition:
- When offline model adapter manifest shows synthetic cited answer and one denied socket

Action:
- Do verify manifest, model, backend and artifact hashes; check each named packet's freeze, private split, same-policy positive and required negatives, distinct roles and source gates before dispatch. Keep missing outer activity residual explicit.

## Improvement: check blocker transition side effects

Condition:
- When owner has answered a QUESTION but it remains the only Blocks link on a blocked story

Action:
- Do inspect parent links and downstream DoD before recommending question closure. Preserve an explicit successor blocker when residual evidence still requires the parent to stay Blocked.

## Improvement: inspect local model role and memory before reader swap

Condition:
- When reader retry proposes a larger locally cached GGUF

Action:
- Do inventory complete model files and distinguish speculative drafter from base model. Compare GGUF size with host memory limit and runtime architecture; requalify host and packet controls after any model, tokenizer, schema or prompt change.

## Improvement: keep large Windows evidence worktrees sparse

Condition:
- When preparing narrow evidence commit from large skills tree on Windows

Action:
- Do create short `.ept/tmp` worktree with `--no-checkout`, set sparse path, then run `git -c core.longpaths=true reset --hard HEAD` inside isolated worktree before cherry-pick. Verify parent, two-file diff, hashes and clean status; avoid full checkout with long paths.

## Improvement: keep case-specific validators private

Condition:
- When a reader packet adds a public schema for an independently selected SDK method

Action:
- Do inspect schema constants, input fields and examples for answer disclosure. Give reader generic shape only; keep case-specific method validator with QA. Verify actual authored code bytes and observed behavior separately from plan shape before claiming code criterion.

## Improvement: review launcher command semantics beyond hashes

Condition:
- When a held host launcher has a valid staged manifest and hash receipt design

Action:
- Do inspect raw shell lines and argument boundaries for malformed tokens before authorizing even benign checks. Hash equality binds broken bytes too; require corrected launcher hash and fresh review after any shell fix.


## Improvement: requalify controls under outer supervisor changes

Condition:
- When a fixture caller adds PID namespace, timeout or cleanup around a reviewed host

Action:
- Do run ordinary controls under same outer supervisor and bind command, exit, descendant cleanup and pipe-unblocking evidence. Check supervisor, outer Linux and inner worker deadline order with startup and cleanup margin. On timeout, retain bounded partial stdout/stderr and nonce-bound phase markers before classifying root cause; a namespace entry marker alone cannot locate a pre-request stall. Treat a later no-process snapshot as limited evidence, not a cleanup receipt. If scoped current-state scans show no remnant, allow QA to consider operational hold clearance for a separately approved fresh preflight while retaining immutable failure and hold evidence and historical cleanup UNPROVED. Don't transfer inner host PASS or accept a receipt boolean as proof.

## Improvement: inspect every host entry path

Condition:
- When a reviewed host script has outer preflight and inner execution modes

Action:
- Do verify input manifest is populated with exact path inventory and bound digest, and inner mode cannot skip outer input/device/resource checks. Require observed descendant cleanup before lane release; launcher exit alone insufficient.


## Improvement: inspect cleanup failure order

Condition:
- When a guide says logout, revoke or cleanup stops background work

Action:
- Do trace SDK call order through exceptions. If revoke or close raises before state reset, qualify success-only behavior and state the residual before source PASS.


## Improvement: resolve candidate in its isolated worktree

Condition:
- When packet cites commits absent from shared root checkout

Action:
- Do locate candidate worktree and run Git blob/diff checks there before declaring continuity blocked. Compare cited source and candidate blobs with staged manifest and actual bytes.

## Improvement: bind benign preflight receipt without broad isolation credit

Condition:
- When QA reports same-policy confinement control PASS from a captured receipt

Action:
- Do independently hash approval, candidate inventory, runtime manifest, task, command and receipt; decode stdout/stderr and inspect each control's actual denial, row digest, EOF, exit and cleanup. Keep reader execution, adversarial isolation and formal acceptance as separate gates.
- Do, for a later approved benign worker result, compare frozen private fixture and scorer against observed request/response frames and output; recompute frame/body hashes. Match approval command digest to fixed argv and result digest to argv plus captured nonce. Verify approved file inventory, EOF, stderr, nonce cleanup and unchanged historical hold before scoped PASS.

## Improvement: quote tracker Markdown safely in PowerShell

Condition:
- When posting tracker comments with Markdown backticks or apostrophes through PowerShell

Action:
- Do use a single-quoted CLI text argument or omit inline code ticks. Escape embedded apostrophes as doubled quotes or use a single-quoted here-string. Read created comment back. Double-quoted PowerShell turns backtick-r into carriage return; unescaped apostrophe breaks a single-quoted argument.

## Improvement: review repeated reader miss against explicit local guidance

Condition:
- When two fresh readers make same recovery error against unchanged public task and private rubric

Action:
- Do verify exact error semantics in pinned SDK, contract and guide; keep each failed score frozen. Treat repeat miss as wording concern only until source or guidance gap proven. For bounded clarity edit, independently bind commit, parent, changed path, Git blob and byte hash; check adjacent recovery guidance for unsupported behavior or private rubric leak. Require QA reanchor and fresh blind score. Don't relax task silently.

## Improvement: keep safe-stop task separate from branch source closure

Condition:
- When approved API variance covers one state but another state has only source-backed safe-stop guidance

Action:
- Do credit safe-stop only to bounded reader task; keep operation/G7 pending until target, effects, errors and post-read meet original BA/SA contract or owner approves explicit new variance. Ask route on existing owner QUESTION before creating another.

## Improvement: inspect accepted artifact variants before delta schema

Condition:
- When designing verifier contract over historical accepted evidence from several partitions

Action:
- Do inspect each accepted artifact map shape, binding digest, operation/case ID field and named author source at frozen revision before defining exact JSON selection. Use accepted digest to disambiguate attempts; require fresh reviewed case provenance only for changed IDs without bound author.

## Improvement: bind provider inquiry to real channel

Condition:
- When approved API clarification needs vendor answer but agent lacks authenticated support access

Action:
- Do draft exact version/state/effect/error/post-read questions, cite source hashes, check supported authenticated route, and record no case when absent. Route submission to enrollment owner; keep source gate pending until written provider reply independently reviewed.

## Improvement: bind tracker author to assigned role

Condition:
- When posting independent review comments as subagent

Action:
- Do confirm assigned reviewer role before CLI `--author`; don't infer role from parent task name or nearby memory file.


## Improvement: review private-score ancestry

Condition:
- When public evidence replaces a provisional private score committed on an earlier branch

Action:
- Do check final branch ancestry and tree for private score bytes and rubric fields, recompute nonce commitment from retained private bytes, and compare public score dimensions with semantic receipt. Use clean ancestry before publication.


## Improvement: compare public score keys to formal schema

Condition:
- When private semantic score becomes a public formal receipt

Action:
- Do check exact required dimension names and identical verdict/evidence values in score and semantic observation, besides hashes and nonce commitment. Mark privacy PASS and schema HOLD separately when keys differ.

`n## Improvement: compare response fixtures before reader dispatch`n`nCondition:`n- When public QA packet projects selected cases from frozen response table`n`nAction:`n- Do deep-compare every selected success and error JSON object with frozen source; flag timestamp string normalization even when instants match. Rehash corrected packet and keep old packet immutable.`n
## Improvement: review delta rows with shared receipt inventory

Condition:
- When several current-asset delta rows join one formal manifest

Action:
- Do verify each row against exact candidate Git bytes and prior tracker approvals, then pass one shared used-path set across all rows. Keep per-ID row PASS separate from aggregate manifest and formal credit.
## Improvement: resolve every public task helper reference

Condition:
- When predispatch task asks reader to use a named local helper

Action:
- Do verify helper bytes exist in supplied public root and are hash-bound. If absent, hold dispatch until QA supplies helper or rewrites task for reader-authored work.

## Improvement: bind original v2 public packet before reader

Condition:
- When a formal v2 supplement uses a fresh role-neutral reader

Action:
- Do verify original supplied public packet exists before dispatch and binds exact task, candidate, extracted skill inventory, contract digest and file set. A relative skill path or later archive index cannot replace packet bytes.

## Improvement: seal private rubric before dispatch

Condition:
- When public reader packet passes hash and file-set preflight

Action:
- Do inspect private rubric status and per-ID oracle binding. Hold dispatch on `DRAFT_NOT_SEALED` even when public bytes and SDK fixture pass.

## Improvement: trace network-denial preflight through named SDK call

Condition:
- When QA claims a predispatch SDK operation network-denial check

Action:
- Do verify the denied path invokes the named SDK operation through its fake transport. A bare socket denial proves only the socket guard. Keep that control preparatory and hold its operation-level claim until an exact request/error observation exists.


## Improvement: compare run times with script order

Condition:
- When formal technical receipt records execution start and end

Action:
- Do compare timestamps with archived script sampling order and captured stdout. If start equals end despite observed multi-step work, hold timing provenance and request a fresh hash-bound run with actual UTC and monotonic elapsed; preserve old bytes.
- Do compare tracker handoff PID, UTC interval and elapsed time with committed capture and receipt. If comment cites another run, hold approval until author binds exact preserved run; rerun only if committed capture itself fails.

`n## Improvement: support reviewed shared reader packets in formal verifier`n`nCondition:`n- When approved workflow batches share original public packet, task, inventory or answer across operation IDs`n`nAction:`n- Do compare verifier singular-case fields with reviewed batch ruling before requiring reader reruns. Bind exact shared bytes and approved ID set, then require per-ID contract, result, score, receipt and role evidence. Keep single-case behavior and negative controls for missing, duplicate, extra or swapped IDs.`n

## Improvement: review paired formal receipt drafts

Condition:
- When developer packages source and semantic receipts from reviewed QA scores

Action:
- Do rehash original public task, packet, answer and inventory; compare per-ID source assets with exact candidate Git blobs and register, semantic dimensions with QA score, and technical receipt with distinct roles. Recompute private nonce plus rubric commitment; confirm oracle bytes stay outside public packet and candidate Git. Test swapped IDs, missing dimensions, FAIL values and overstated execution scope in memory. Keep draft PASS separate from formal verifier and aggregate approval.
`n## Improvement: keep Windows review worktrees shallow`n`nCondition:`n- When adding a worktree for a repository with deep REST evidence paths on Windows`n`nAction:`n- Do place it at shortest path under `.ept/tmp` and enable `core.longpaths` before checkout. If checkout fails, use existing clean worktree on a new branch; do not rely on partial checkout.`n
## Improvement: separate technical PR review from GitHub approval

Condition:
- When a release procedure asks for independent PR review

Action:
- Do require independent technical diff review; require GitHub approval only when actual branch rules demand it. Preserve user's merge control.


## Improvement: read full owned path scope before byte comparison

Condition:
- When deciding whether a deployed story's assets match a release pin

Action:
- Do read owning story and TESTEXEC path scopes, including sibling guide and example trees; compare every owned prefix before claiming byte continuity. Correct a scoped miss in tracker immediately.


## Improvement: separate byte continuity from fresh fixture replay

Condition:
- When release candidate copies reviewed QA archive and unchanged guide/example bytes but archived probe embeds old transient path

Action:
- Do carry historical reader verdict only with exact source and evidence hash binding; keep old execution historical. For fresh probe claim, rematerialize identical inputs in isolated expected path, run unchanged probe with network denied, retain command/output/exit/UTC hashes. Don't require fresh reader solely for unchanged bytes.


## Improvement: verify archived filenames in release docs

Condition:
- When release prose names reviewed evidence files copied from an archive

Action:
- Do compare every named relative path with exact candidate Git tree before approval. A correct directory and evidence hash cannot validate a wrong basename.

## Improvement: separate Deployment status from pinned acceptance

Condition:
- When ranking Deployment stories for a scoped release

Action:
- Do compare each story's accepted operation rows, formal manifest and archive files, and owned Git blobs at the actual parent pin. Treat historical QA closure and tracker Deployment as candidate inputs until pinned evidence and exact-tree review agree.
- Do count archive files from complete machine-readable Git tree output with an explicit path prefix. Don't use truncated terminal output to calculate release totals; compare later candidate bytes before restoring historical accepted files.


## Improvement: treat publishable evidence paths as public

Condition:
- When an archive manifest labels operator or scorer files private but stages them in a public Git candidate

Action:
- Do inspect scorer scripts for expected outcomes and fixture assertions. Keep private bytes in controlled archive; require reviewed safe public projection before push. Don't infer confidentiality from directory label.

## Improvement: preserve accepted fixture bytes in test repairs

Condition:
- When a test flake comes from repeated loading of an accepted example with incidental time-dependent bytes

Action:
- Do first test whether one captured example can serve both expected and sent requests while keeping exact wire assertions. Prefer a scoped harness fix that preserves accepted example hashes; require new semantic evidence and register rebind if example bytes change.

## Improvement: inspect public SDK surface in scored plans

Condition:
- When independently reviewing a QA pass for reader-authored SDK code that was not executed

Action:
- Do verify each response attribute and wrapper lifetime against the pinned SDK public class before approving procedure or success checks. If an attribute is absent, hold the score and let QA rescore the frozen attempt.

## Improvement: test new recovery branches under failure

Condition:
- When a one-off tracker repair adds a new frontmatter insert path beside an existing replace path

Action:
- Do reject duplicate fields before insert and test fault, lost-response and repeat behavior on the new path itself. Existing-route tests do not prove new-path safety.

## Improvement: recheck child inventory after recovery audit

Condition:
- When a tracker recovery writes an audit comment before changing parent status

Action:
- Do reread child IDs, types, parents and statuses after the comment. Compare exact parent bytes immediately before atomic replacement. Reject newly added QA, closed deployment, or intervening parent edits; test insertion and byte drift during the audit step.


## Improvement: inspect wrapped source claims

Condition:
- When a QA verdict says a guide lacks a claim found by keyword search

Action:
- Do read surrounding heading and multiline paragraph in the exact frozen guide before marking reader text unsupported. Single-line search can miss wrapped claims.

## Improvement: keep historical test fixtures hermetic

Condition:
- When regression tests model an older engine or accepted revision

Action:
- Do verify tests run from a shallow checkout without fetching old Git objects. Keep reviewed historical bytes as bounded fixtures, and test successor rejection with current code.

## Improvement: keep tracker hashes literal in PowerShell

Condition:
- When posting Markdown tracker comments through PowerShell CLI

Action:
- Do avoid PowerShell backtick delimiters around hashes. Read comment back through CLI and compare exact digest before citing review ID.

