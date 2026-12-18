Subject: Q202 scoped T08 T10 guard candidate
Created: 2026-12-16T14:37:46
Updated: 2026-12-16T14:37:46
---
## Evidence
- Candidate 0076140 on 97ac24b changes only tests/test_offline_topic_acceptance.py. Exact 13 T08 and five T10 reviewed IDs use design-only scope. T07 keeps Spark-specific scope.
- py_compile and diff check passed; nine negative controls passed. Against QA draft 9BA306E4 the selected gate fails at T08.choice.C01. All 18 new rows lack answer_path, answer_section, qa_score_comment, negative_boundary and public_case_sha256.
- QA owns expected.json and must bind real frozen evidence or return unsupported rows to PENDING. No fixture or G2/G5 approval.
## Files
- Modified tests/test_offline_topic_acceptance.py only in commit 0076140.
