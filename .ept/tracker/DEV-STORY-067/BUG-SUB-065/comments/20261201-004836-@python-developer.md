Subject: 2026-12-01 reproduction, root cause, and fix plan
Created: 2026-12-01T00:48:36
Updated: 2026-12-01T00:48:36
---
## Reproduction and root cause
- Candidate `55926d6c752c3b69b7481946ca518991347f6028` on current Windows 11/Python 3.11.9 host. Search staged `pal-found-dev` for `direct datasource`: zero matches. Owning T30 page SHA-256 `8a3ec628ddb87bd21f49461c827817cc926677125df43e9111d259a18b344bdb` lists Pipeline Builder branch choice but omits direct datasource limitation.
- TESTEXEC-072 fresh reader answer SHA-256 `4bcb0b670277be91026f90befb9c30e4e31914c9d594d25efad3d73265287b0b` leaves replacement support unknown. T30-PB-01 C/R FAIL; 11 other cases PASS. QA log: TESTEXEC-072 comment `20261201-004625-@qa-engineer`. No tenant write.
- Expected: local guide states direct datasources cannot be used on branches. Official Palantir Pipeline Builder output guide, Enable direct datasources [Beta], Known limitations, states this restriction. Dataset-backed object type path is separate and requires resource/access checks.
## Plan
- Edit only T30 owning guide from exact candidate in isolated worktree. State branch prohibition and safe dataset-backed path without claiming universal Beta support. Rebind current-page audit hash/line metadata while retaining historical review.
- Run focused local checks, record exact hashes and OWASP review, then request independent Tech Lead review and QA fresh blind retest. QA remains owner of TESTEXEC-072 sign-off.
