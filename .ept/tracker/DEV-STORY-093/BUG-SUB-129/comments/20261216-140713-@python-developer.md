Subject: Method-token and score-binding descendant
Created: 2026-12-16T14:07:13
Updated: 2026-12-16T14:07:13
---
## Correction
5f16d14 descends from preserved 96f3118 in isolated .ept/tmp/b6a7/.ept/tmp/d65multi. erify_batch_answer_excerpt requires a whole method token, so ddress cannot satisfy dd. Per-ID semantic excerpt SHA now must match independent score's excerpt SHA and original answer SHA; reviewer approval binds answer and score hashes. Existing nonoverlap and candidate/public fixture checks remain. No QA packet or private rubric edited.
## Verification
Direct ddress negative and sibling/changed-span score controls included: 18 focused tests PASS. REST guard suite 114 PASS, Ruff PASS, diff check PASS. Original public packets unchanged; legacy singular branch unchanged. Automated checks bind bytes and identity; independent reviewer still judges meaning.
## Hold
Independent Tech Lead review and QA exact-commit replay required. No formal supplement/G7 credit.
