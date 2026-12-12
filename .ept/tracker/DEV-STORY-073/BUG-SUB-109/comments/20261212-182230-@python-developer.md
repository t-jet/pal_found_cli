Subject: 2026-12-12 historical archive continuity and hold
Created: 2026-12-12T18:22:30
Updated: 2026-12-12T18:22:30
---
## Archive readback, 2026-12-12

Root cause remains publication integration: the closed synthetic TESTEXEC-067 evidence was not in the checked 9644639 tree. The existing historical archive fixes byte preservation only. No duplicate archive was created.

- Immutable archive commit cc1d2cb83a148164cd4c9de749ccab7e9b9c47c3 contains 891 paths under maintainer/evidence/rest073: 890 frozen files plus archive-index.json SHA-256 46ed0cfa4f7ebc66b0b6072e358798f3bf288666e82065288c120c87677d253a. The subtree Git tree d85a5894cbc025d44801c08e821491f7f286d2a0 is identical at adopted 6ef87bb6eeb48f81163da648f70b320e3e6887d0. Current skills main HEAD 70494ee does not carry this archive; this comment binds adopted 6ef only.
- Independent local verification read all 890 indexed original files and archived copies: zero missing and zero length or SHA-256 mismatches. Reader-v6 holds 868 original traces, 4826361 bytes. Forty-eight unique archive operation IDs exactly equal DEV-STORY-073 partition IDs and partition SHA-256 017ec8aa12d0a850dd391ab0fbf961d3cfaf81f74f7eef2880948b00c53aee0c; 48 case IDs are unique. Temporary verifier: .ept/tmp/rest073_bug109_archive/verify_archive.py, exit 0.
- Archive index binds frozen source candidate 55926d6, SDK 1.101.0, case source/assets/citations, source author, QA executor, phase-one reader, technical reader, semantic reader and independent reviewer through TESTEXEC-067 comment 20261204-171924-@tech-lead. It retains v10 56 failed rows, v11 three failed recovery dimensions, old register anchor and 12 stale behavior hashes. Scope is synthetic current-host MockTransport, with no live tenant effect. Tech Lead, QA and Architect independent exact-byte reviews are in this ticket at 20261205-153506, 20261205-153508 and 20261205-153554.

## Hold

At 6ef87bb, all 48 REST073 register rows remain independent_qa_status pending with no QA agent; maintainer/rest-domain-formal-qa-073-acceptance.json is absent. Q234 owner approved narrow NOT_TRASHED variance, but Q234 remains In Progress and ANCESTOR_TRASHED effect/error review remains pending per QA 20261211-183305. Q233 requires 32 direct ID review, 16 unchanged ID hash continuity, and a fresh isolated 48-operation reader retest on final immutable candidate through TESTEXEC-064. Final manifest and register promotion await those reviews and QA verification. BUG-SUB-109 remains In Progress; no formal 48-row PASS, G7, 425-operation or release claim.
