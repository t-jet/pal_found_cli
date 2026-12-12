Subject: 2026-12-12 current REST asset delta verifier candidate
Created: 2026-12-12T21:48:07
Updated: 2026-12-12T21:48:07
---
## Implementation and evidence
- Committed skills candidate 4693576021aa583d88ac66b1dc7b350e862f2bd8, child of reviewed a68c33e9. Modified tests/fixtures/offline/rest-acceptance/formal_domains.py and tests/test_offline_rest_acceptance_guards.py only; both exist in isolated .ept/tmp/dev065_delta worktree. No QA artifact, document, or historical report changed.
- Compares accepted behavior and example paths/digests with immutable a21a3be register. Requires a sorted exact current delta manifest and candidate/tree Git binding for every changed accepted ID. Selects historical case author from accepted artifacts, including REST071 attempt1, REST072 named case, REST074 canonical identical copy; REST085 missing case takes the fresh QA case route. Rejects conflicting author, missing receipt, copied/stale assets, missing example source claim, placeholder observations, role overlap and receipt hash mismatch. QA private expectation provenance and tracker comments require external QA/TL readback; public verifier checks only commitment shape and Git bindings.
- Verification: full guard suite 98 passed; Ruff check exit 0; py_compile exit 0; git diff --check exit 0. Existing a68 formal adapter still stops at the known six Build register pointer drift before the new gate, so no formal 425 or G7 credit.
- OWASP self-review: Git paths reject traversal/absolute aliases, evidence is read as immutable blobs, no network dispatch or secrets introduced, and missing/conflicting evidence fails closed. Independent Tech Lead exact-commit review requested before integration.
