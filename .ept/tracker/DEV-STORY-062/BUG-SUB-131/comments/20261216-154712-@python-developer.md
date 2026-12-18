Subject: T05 exact guide correction for independent review
Created: 2026-12-16T15:47:12
Updated: 2026-12-16T15:47:12
---
## Candidate
Isolated skills commit `b227e222bef8a27a9eebe55582c653c24236973b` descends from protected Compute source `becf1e0e5443281adc3c97da5972c5d77082a911`. Exactly one file changed: `.agents/skills/pal-found-dev/references/pipelines/testing.md`; SHA-256 `5c6b7296ddc53674229eb68065ff204a3b38166624433a0130710629b1b942b3`, 120 lines. Clean `git -c core.whitespace=cr-at-eol diff --check`.

## Scoped edit
Expected result now directs a supported build to Builds/dataset History for failed expectations and Job timeline Expectations for check results/breakdown. It keeps output contract comparison after successful build and preserves Preview limit. Source list adds `https://www.palantir.com/docs/foundry/maintaining-pipelines/define-data-expectations` at line 120. It removes the unsupported generic build-report severity list. Official source basis: canonical QA `20261216-154545-@qa-engineer` and independent Tech Lead `20261216-154544-@tech-lead`, full-body SHA-256 `6cd3e9316c3648e0f313fe2859f0126c2c46cfb6d25f35d0ba360dabb1655708`.

## Review request and limits
Request independent Tech Lead source/wording review and QA exact candidate review before rebinding current T05 author/audit metadata. Existing audit file row still refers to old QA-reviewed page, so this guide-only commit is a review checkpoint, not a release candidate. Historical TESTEXEC-062, reader evidence and QA expected.json untouched. T05.procedure.C05 and tenant execution remain PENDING.
