Subject: Reproduction and 14-page renderer plan
Created: 2026-12-05T15:48:50
Updated: 2026-12-05T15:48:50
---
## Reproduction and scoped plan
Indexed SA-DES-014 section 2.2, BUG-SUB-047/048 and BUG-SUB-111 reviewed. On 6f1cf241 descendant, fourteen primary contracts remain blank while reviewed stage 55926d6 has bounded purpose text. Read-only exact ID/path/source-hash diagnostic .ept/tmp/bug111_wider_audit.json SHA-256 9f71b7d7a23ac6862e0fdcf754c9a6339e7dc153bb7efc05f56814decac5026e; QA independent reproduction comment 20261205-154311. Both stages bind same SDK 1.101.0 source/doc hashes. Windows PowerShell, pinned source commit 168d519; no tenant call. Root cause: current renderer dropped fourteen historical source-silent fallback notes.

1. Restore only fourteen historical, source-grounded entries in existing renderer mapping; keep BUG111 three notes and Resource.restore uncertainty intact.
2. Deterministically render twice from pinned source, compare all tracked bytes and 425 operation identities; copy only fourteen generated contract pages with Windows newline normalization for diff check. Add focused guard covering all seventeen note IDs and page purposes.
3. Run focused and adjacent tests, lint, OWASP review; commit only renderer, test and fourteen contracts. Request independent Tech Lead/source and QA review. Leave TESTEXEC-063 and G7 pending.
