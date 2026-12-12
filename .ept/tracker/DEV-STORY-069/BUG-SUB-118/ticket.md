---
id: BUG-SUB-118
type: bug_subtask
title: Purpose supplement reader omits required decisions in 12 of 14 cases
status: In Progress
created: 2026-12-12
updated: 2026-12-12
priority: High
assignee: python-developer
reporter: qa-engineer
---

# Purpose supplement reader omits required decisions in 12 of 14 cases

## Description

The first Q249 host contained Purpose reader attempt produced incomplete answers in 12 cases. This is a reader acceptance defect. Current contract source review remains scoped PASS; this result does not identify a product guide defect.

## Severity and affected version

High. Skills candidate `49b790b1fb255025855c669794f819233c86edc5`; Purpose packet manifest SHA-256 `5326bcd3cc4f8fbbd6bdbf47a0552c357dfd8cba98580485f2f6a49e8d0b025c`; GGUF adapter SHA-256 `923d6e43e2e134d382e1d3d95f1bb7817571d9b38c238a125c721b1378596d84`; v3 host seal SHA-256 `dc2c878a760129b6827a0fef79a723d11692408172eab649a6fb5f54c74eba29`.

## Steps to reproduce

1. Use approved Q249 packet and host with QA receipt SHA-256 `76a18d63c3b816145ebffd6ff1f2e13396a18b2db74243cc46ed484da513f2c0`.
2. Run `wsl.exe -u root -e bash /mnt/e/learn/GenAI_Foundations_DA/git/foundry_cli/.ept/tmp/purpose063_gemma_host_49b790b_v3/run_host.sh --dispatch`. Namespace setup runs as root; chroot reader runs as uid 65534 without network.
3. Compare frozen answer SHA-256 `223219bb5d96415a51ab77cb8d6f3e72ac08ebde4e851122b357cad335c8f87d` to private oracle SHA-256 `808524806065d1f8a52e90fd0ed95dcbd1826d487a9fd11273063e7657688354` across five dimensions per case. QA score SHA-256 `96b517e5551a8182b01f00b803b38b3cf56a73005b616d630be728fd78d97363` received independent Tech Lead review in TESTEXEC-063 comment `20261212-125231-@tech-lead`.

## Expected behavior

Each answer states exact target and selector, source backed purpose and effect, bounded result verification, one uncertain or unsupported outcome with safe recovery, and valid supplied local heading citations. No answer claims a live tenant result.

## Actual behavior

Fourteen reader subprocesses exited 0, but only F071-09 and F075-25 satisfy all five dimensions in the independently reviewed QA score. Twelve cases omit at least one required selector, verification or recovery step. F087-17 also cites a heading absent from the named local file. Current score: 2/14 cases and 50/70 dimensions PASS. No formal 14-operation acceptance.

## Acceptance criteria

- Root cause documented for incomplete answers and false citation, separating reader capacity or prompting from guide defects.
- Versioned reader, public task or host correction binds exact source and keeps private oracle outside reader execution.
- Fresh run of all fourteen cases uses independently reviewed same policy controls and distinct reader, scorer and reviewer.
- Each applicable dimension and citation passes independent QA and Tech Lead review before formal supplement credit.
- Original answer and score hashes remain immutable for comparison.

## Related documentation and evidence

- `TESTEXEC-063` comments `20261212-014053-@tech-lead`, `20261212-014208-@qa-engineer`, `20261212-015209-@qa-engineer`, `20261212-125130-@qa-engineer`, and `20261212-125231-@tech-lead`.
- `.ept/tmp/purpose063_qa_score_v1/score.json` is private QA scoring evidence; `.ept/tmp/purpose063_gemma_host_49b790b_v3/reader_output/answer.json` is frozen reader output.
- `.ept/docs/deliverables/qa/WORK-017-non-a01-reader-acceptance.md` governs packet and score checks. `.ept/docs/deliverables/development/FEATURE-015-rest-authoring-contract.md` governs REST source/contract scope.
- Linked parent `DEV-STORY-069` and execution `TESTEXEC-063`. No live tenant effect.
