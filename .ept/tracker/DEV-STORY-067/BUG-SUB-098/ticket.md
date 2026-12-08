---
id: BUG-SUB-098
type: bug_subtask
title: Release candidate omits reviewed compatible OSDK branch workflow
status: Resolved
created: 2026-12-04
updated: 2026-12-04
priority: High
assignee: python-developer
reporter: qa-engineer
time_spent_hours: 0.17
---

# BUG-SUB-098: Release candidate omits reviewed compatible OSDK branch workflow

## Description

## Severity and affected version
High static source-fidelity regression in skills main 0377ced59e1155724a79771cecb1c4e17a73b22c and integration c82c4a4065007161a3340df8bd0df857acc73ce3. No tenant invocation.

## Reproduction
Read exact Git object `.agents/skills/pal-found-dev/references/branching/integrations.md` at main 0377ced, SHA-256 65854e4e747403cc56833fb6d80e5aee80ffd0d0f17c789166e0e272ac19bead. Lines 10-11 say generated external OSDKs are not themselves branchable; lines 46-47 direct external React/OSDK to separate release. Compare closed BUG-SUB-038 independently reviewed correction retained in 4e6824cd553821a3e256d34e7734f2de32cea80b, guide SHA-256 4b2e4f5c6ee5a4cfe25eaeef0b555c3fade1808617b1cf32dbf756818969d1bd. Corrected lines 10-12 state Developer Console can generate an OSDK from branched definitions for compatible React applications; lines 22-38 give bounded TypeScript/npm/Vite prerequisites. This correction is absent from both remote release refs.

## Expected
DEV-STORY-067 and closed BUG-SUB-038 require accurate local compatible Developer Console OSDK branch path, its prerequisites and availability limits, with separate deployment verification. Keep no installation/copy prose from closed BUG-SUB-045.

## Actual
Current release candidate repeats the blanket external-OSDK exclusion. Prior BUG-SUB-038 QA verification applied only to isolated corrected candidate and cannot support current candidate. This is separate from BUG-SUB-097 direct datasource restriction.

## Fix and QA plan
Developer reconciles reviewed compatible OSDK path with current candidate and BUG-SUB-097 correction without overwriting later content; updates exact page/audit bindings and tests; obtains independent source/Tech Lead review. QA then runs all twelve TESTCASE-072 cases with fresh blind reader on one immutable candidate and retains logs. Do not reopen or edit closed BUG-SUB-038.

## Acceptance Criteria

- [ ] TODO: Define acceptance criteria

## Related Documentation

TODO: Add links to related documentation

## Notes

TODO: Add any additional notes
