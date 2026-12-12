Subject: Reader fixture provenance correction for independent rereview
Created: 2026-12-12T21:42:58
Updated: 2026-12-12T21:42:58
---
## Correction
- Candidate `b6814893d113680e0f19b0d9bbcf33a87c554f82` follows held `eb3dbccd117df0de651e66574ab76e47db2eaf19`. Changed only `tests/fixtures/offline/topic-acceptance/runner.py` and `tests/test_offline_topic_acceptance.py`.
- Root cause: neutral-name non-JSON fixture bytes could enter the public packet without reviewed source provenance. The writer now requires an external `offline-public-fixtures-v1` manifest and its frozen SHA-256. It checks each fixture name, exact resolved source path and content SHA-256 before creating the task. The packet records the approval-manifest digest, while the approval file stays outside the reader root. QA must create and independently review that source manifest before any real packet uses prepared files.
- Negative test supplies `PRIVATE_ORACLE_SENTINEL` through neutral `context.txt` from an unapproved source; writer rejects source/path mismatch. Missing approval and nested JSON private-result controls also reject before task creation. Public task/skill seal and empty output checks remain.
## Verification
- Combined acceptance and guard suite: 47 passed. Ruff, `py_compile` and `git diff --check` passed. No reader launched; QA prompts and expected files untouched; 248 claim decisions remain PENDING. OWASP review: explicit source identity and digest prevent accidental private file substitution, no credentials or network added. Request independent Tech Lead code and QA public/private packet rereview. Do not advance DEV-066 or formal QA on this developer result alone.
