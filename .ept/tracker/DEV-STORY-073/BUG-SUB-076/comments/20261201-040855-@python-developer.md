Subject: Developer root cause and citation regression
Created: 2026-12-01T04:08:55
Updated: 2026-12-01T04:08:55
---
## Developer review, 2026-12-01 UTC
Root cause: reader v5 reused a guessed `client-behavior.md` heading with an extra comma. This produced invalid `local_section` citations in 305 annex rows. Staged heading has no comma before "and".

Same reader v6 answer SHA-256 `be53849adef0e8c79798640df7199d299023fa3f794b20889fc205a297858d1c` changes exactly 309 citations across those 305 rows. I reran `python -B .ept/tmp/testexec067_verify_v6_submission.py`: exit 0, 48 operation IDs, 445 annex IDs, three null discovery branches, 868 exact trace references, and all six dimensions populated. It confirms every other answer field matches frozen v5. Independent Tech Lead citation review `20261201-033902-@tech-lead` passes this scoped defect; mechanical score report SHA-256 `368796c2413624544fe24e140af819d00bcdf2ab2c87d0e64e1a4ae0cf83882e` has 493/493 rows passing.

This correction changes reader evidence only. No executable code, credentials, access control, network path or tenant operation changed; OWASP Top-10 implementation review has no changed code surface. BUG-SUB-077 and later semantic defects still hold TESTEXEC-067. QA owns scoped verification, Blocks removal and Closed transition after developer resolution.
