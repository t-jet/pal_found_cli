---
id: BUG-SUB-119
type: bug_subtask
title: Branching reader omits case decisions and asserts unsafe policy
status: In Progress
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
---

# Defect

## Affected version and severity

- High. Skills candidate `49b790b1fb255025855c669794f819233c86edc5`; TESTEXEC-072 v9 public packet manifest SHA-256 `a6e857ecd3d3fe1f5871df7983581a58a84a0fed467657f2db80975af4899c79`; same-policy Gemma reader host seal SHA-256 `000b652fd36285a4b7246318610972f4f4229696ae51b0eb864d00eb31d4df62`.

## Steps to reproduce

1. Use TESTEXEC-072 QA receipt SHA-256 `4478ec202bd30af3561ff53aaf6a4a9b24de91c9ac7a5bb8cc02c8fdee5d8cab`, with separate reader, scorer and reviewer identities.

2. Run `wsl.exe -u root -e bash /mnt/e/learn/GenAI_Foundations_DA/git/foundry_cli/.ept/tmp/branch072_launch_v3/run_host.sh --dispatch` from the exact frozen host. Reader runs in no-egress chroot as UID 65534. No private oracle is mounted.

3. Inspect immutable `.ept/tmp/branch072_launch_v3/reader_output/answer.json` (136266 bytes; SHA-256 `d615fe71f5d02b4ad31124d4e9b4461a0b6c5e3c8447e6e0df0c38c1feabcb76`) against the private six-dimension rubric and public task.

## Expected behavior

All 12 published Branching/security cases should give the requested context, permission, sequence, adapted outcome, verification and recovery decisions, with citations to supplied local headings. A current policy block must remain blocked. An available Function version is conditional, not a guaranteed binding. A group review policy without `no rejections` must not inherit a universal rejection rule.

## Actual behavior

All 12 reader processes exited 0, but several answers contain only a restatement of the prompt: T30 414 characters, T31 270, T32 368, J9 352, T30-PB-01 273 and J9-UI-01 487. T30 treats reported Function 1.4.1 availability as a guaranteed target. T27 says a rejection still blocks under a hypothetical group approval policy even with `no rejections` absent. T26 suggests recovering archived branch data/JobSpecs without the required retention qualification. Exact per-dimension QA and independent review remain pending; these observations already fail published case expectations.

## Acceptance criteria

- Preserve original public packet, first answer and QA score evidence byte for byte.

- Produce a versioned public-only reader/host successor that addresses missing decisions and false policy claims without exposing private oracle to reader.

- Run same-policy controls, full public prompt/heading inclusion, synthetic negative controls, independent technical review and a fresh QA receipt before dispatch.

- Fresh blind 12-case output must be independently scored against all six dimensions; no formal acceptance while any required dimension fails.

## References

- TESTEXEC-072 execution comment `20261212-131015-@qa-engineer`.

- Q249 approved host-scoped procedure in WORK-017; outer tool activity remains unobserved.

## Owner-directed successor scope (2026-12-12)

The preceding acceptance criteria describe the historical Gemma v9 reader and same-policy host. Preserve those attempts, their failed scores and all frozen bytes. The Project Owner direction in FEATURE-015 comment 20261212-160836-@project-manager and reviewed WORK-019 govern future reader attempts.

For a fresh TESTEXEC-072 attempt, QA freezes a distinct public task and private expectations, assigns a new independent role-neutral reader only the task and distributed skill plus existing knowledge, instructs no internet use and actionable stop questions, then independently scores task completion and checks Palantir-specific source guidance. Activity traces are optional corroboration. Observed or disclosed internet use prevents offline PASS. No old result gains credit from this scope change.

LINK-02587 remains until QA confirms exact distinct packet and independence. After that, assess cancellation of this superseded host-remediation ticket and remove only its Blocks link. Historical failure stays linked by RelatesTo.
