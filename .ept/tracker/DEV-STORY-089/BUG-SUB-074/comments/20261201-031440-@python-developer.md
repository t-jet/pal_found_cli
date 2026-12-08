Subject: Reviewer correction: output code disclosure
Created: 2026-12-01T03:14:40
Updated: 2026-12-01T03:14:40
---
## 2026-12-01 correction

- Tech Lead showed v2 semantic fallback rejected equivalent A05 text acknowledgment lost because private comparator required ack_lost while public prompt specified only string. The public contract was incomplete.
- V3 public prompt now prescribes neutral output codes for every arbitrary A01-A05 reason, delivery and path label. The assessor keeps factual fixture outcomes private. Flow SHA-256 7b8f76bc95a15c28e606e8462589d2adfbf15cbe6bb9d0a8042197c1be8d3b65; prompt SHA-256 83441e29607e1eaa57e272f2f046ee37df399f80349cbaaf479c6c63a5a90b40; runner unchanged from v2 SHA-256 cb9f308870ebbb7a8d8c96df2a05b5f339ec699c5796af46b5d728f540a9cc2a.
- Preflight PASS. Controls: 8 authored positives, 6 semantic positives, 23 annex negatives, including wrong labels for each A01-A05 and authored/observed A09 rejection. OP24 ten adverse controls and all 294 rubric dimensions retained. Independent rereview pending.
