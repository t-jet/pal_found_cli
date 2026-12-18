Subject: User pair a7 synthetic technical receipts for independent review
Created: 2026-12-16T13:44:48
Updated: 2026-12-16T13:44:48
---
## Evidence
- Candidate `a7a959e857cc6c2cf8da1e30e10b52fcce3a7c06`; technical-only commit `030ce23f6c139cb2d2da48ded42a378954a95149` in isolated `.ept/tmp/user_profile_tech_a7`. Six new files: two probe scripts, raw observation, capture, and per-ID F071-20/F071-23 technical receipts. QA public packet and private score unchanged.
- SDK 1.101.0 `foundry_sdk.v2.admin.user` SHA-256 `f010b1ecf9b43f246240b8e13c34e05b37036f6febe48794e29b77dbef91cd0b`; original supplied packet SHA-256 `457dc5a4...`, task `5051dca7...`, inventory `edc72723...`. New contracts: F071-20 `d545e689...`, F071-23 `da785f22...`. Frozen independent REST071 case literals drive separate SDK MockTransport calls; distributed examples are not used as oracle.
- Exact receipt hashes: F071-20 `5c30788fde35298d87eb12e6f1ec3954b3e2a835b7499de5dbfff27d30c05159`; F071-23 `07edec292f599da354241c8bbff560ea54e2a59ccd718b0346fd4f07f046ae0d`. Both show exact GET path/Accept, typed JSON or binary response, named SDK errors (1 and 5), and same-process DNS/socket/public HTTP denial with outbound 0. Child PID 32360; UTC capture 2026-12-16T11:43:04.892822Z to 11:43:05.738312Z; elapsed 844000000 ns; exit 0; stdout retained.
- Ruff, AST, v2 required-check schema and staged diff check passed. OWASP self-review: synthetic token and user/image only; no secrets, real identity, tenant call, outbound dispatch, or write operation. Await independent Architect or Tech Lead technical/source review before approval or 14-ID manifest.
