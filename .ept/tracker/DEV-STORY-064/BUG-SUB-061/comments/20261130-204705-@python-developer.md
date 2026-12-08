Subject: Scoped guide fix and developer checks
Created: 2026-11-30T20:47:05
Updated: 2026-11-30T20:47:05
---
## Root cause and correction
- At skills candidate `d4bcc1a`, each object-set load record marked `--select` required while the input guide prohibited combining it with `--select-v2`. Readers could not follow the approved selectV2-only route.
- Isolated skills commit `5dc56b01ca6ce6d6c4f742710e184d09c65f2e20` changes only two owned pages: `inputs.md` SHA-256 5F9130EF3CD4ECE82D033417790AA8DCBC1B2171BB1E3D6AECB091DA5DEDB8AB and `ontology-object-set.md` SHA-256 AA5464100BDB936145345B34B319EAC0FF86F8ECE3DBAD13AA16EF31A0F1057B. Parent is `d4bcc1a067fee9f7b610c144657bcf2359dacd61`.
- Guides now state one nonempty selection family, selectV2-only with no select field, native select-only path, pinned SDK 1.101.0 compatibility and pin-drift boundary. Three examples use typed base ObjectSet and PropertyIdentifier; the two beta routes show `--preview`. Missing/dual/empty/malformed input and missing preview are described as pre-network failures. Read access, enrollment, finite timeout/paging, HTTP and object-set limit errors, and offline evidence limits are explicit. No empty-select workaround or tenant-success claim.
## Checks and handoff
- Parsed all three exact examples with reviewed CLI `bfbaa98` under SDK 1.101.0 overlay: operation, ObjectSet JSON, selectV2 JSON, absence of select, and preview flags match. All changed local links resolve. Two-file diff --check PASS; worktree clean. Time spent 0.1 h recorded in ticket field.
- QA frozen oracle is comment 20261130-204413. Requested independent QA and Tech Lead source/semantic review of exact commit. Hold status In Progress until those verdicts; TESTEXEC-066 isolated reader remains separate.
