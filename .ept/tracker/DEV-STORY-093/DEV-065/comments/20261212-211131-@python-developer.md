Subject: WORK023 case author evidence gap
Created: 2026-12-12T21:11:31
Updated: 2026-12-12T21:11:31
---
### Design implementation hold
- WORK023 SA commit 457530f requires each current asset delta row case_author to equal frozen case manifest author_identity. Historical REST075/077/079/087 have bound formal_cases manifests. REST071 acceptance records case_author and earlier/attempt1 case files; REST085 acceptance lists no formal case manifest or case_author. REST072/074 provenance also needs exact accepted artifact selection.
- Current six Build deltas are in REST075, so this does not change their historical identity. A future changed REST085 asset cannot pass the proposed general gate without an authoritative frozen author binding. Infer no identity from current register author_agent.
- Await Architect/BA clarification and reviewed design for absent or alternate case-author provenance. Commit a68c33e9 stays immutable; no delta code or formal credit.
