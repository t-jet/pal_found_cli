Subject: Reviewer v4 false-positive correction
Created: 2026-12-01T03:32:02
Updated: 2026-12-01T03:32:02
---
## 2026-12-01 v5 candidate

- Tech Lead v4 HOLD found two false positives: authored A09 8-leaf record bypassed full public 3,732-leaf rule, and A08 accepted a nonexistent fragment on a valid page.
- V5 runs A09 semantic validation for every record before any author equality path. It requires exact 30,819 local links, 4,371 file hashes, no missing entries, and all 3,732 sorted contract/model page paths from the frozen manifest. Authored eight-leaf evidence now rejects.
- A08 path form now requires the exact H1 slug on the hash-bound page; qualified H1 form remains valid. Public prompt states slug rule. Nonexistent anchor rejects.
- Frozen flow SHA-256 623d1aff0fe7d077086e0cdc1f2a52140c401b8bb6862013f0c9d79b98e2120c; runner SHA-256 452701486018ac3cb1cc6143249bb30f6cd59245859a1cd03cbb16cca78e80fd; public prompt SHA-256 cea27744d2c9000ba16622f58443ef03da7859b26d192bec9ffb5e8cc03f6c0d. Preflight and controls exit 0: eight authored and eight semantic positives, 31 annex negatives, 294 rubric dimensions. No collect or reader edit; independent rereview pending.
