---
id: BUG-SUB-135
type: bug_subtask
title: T39 raw Parquet example leaves output path property ambiguous
status: Closed
created: 2026-12-20
updated: 2026-12-20
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.1
---

# N03-A invalid raw output path call

## Reproduction

At public skill commit `46aa9b9d178a93b7250f4eefabcd852a88c4cd12`, TESTEXEC-087 fresh reader answer `.ept/tmp/testexec087_qa_v3/reader_answer.md` SHA-256 `A52341B26C8190A5FA1B61D0684FB8BB530937C00063EE4A7E70AA7A7C83D619`, section N03-A, drafts `Path(result.path_for_write_table())`. Public task asks for raw Parquet through `path_for_write_table` and `write_table`.

## Expected

Use `result.path_for_write_table` as a property. Put only Parquet in that folder, then pass the folder to `write_table`. The [official Advanced compute page](https://www.palantir.com/docs/foundry/transforms-python/advanced-compute/) shows `my_output.write_table(my_output.path_for_write_table)`.

## Actual

Reader calls the property as a function. Its draft would fail before the output write if the property returns a path string. Supplied T39 guide names the property but illustrates direct Arrow table writing rather than a worked raw file route. N03-A procedure and output checks fail; other N03–N07 cases remain separate.

## Acceptance criteria

- Add one short source-bound raw Parquet route with property syntax to the T39 guide, preserving the Arrow alternative and no tenant or GPU claim.
- Independently review exact guide/source bytes and run a focused guide check.
- Seal a fresh public packet on the corrected snapshot; rerun N03-A with a fresh role-neutral reader and private score review.
- Preserve the failed historical answer and score. Do not mark TESTEXEC-087 complete while N03-A fails.

## Related documentation

TESTCASE-088; TESTEXEC-087; DEV-STORY-095; WORK-043 QA design; official Advanced compute page above.
