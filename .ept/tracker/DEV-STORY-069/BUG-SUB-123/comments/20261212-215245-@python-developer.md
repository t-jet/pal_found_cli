Subject: Coherent Build and Widget register integration plan
Created: 2026-12-12T21:52:45
Updated: 2026-12-12T21:52:45
---
## Integration baseline
- Source-reviewed BUG-SUB-126 commit 8268c327b07f90c549602f81adefb06ce3e17ec7 is descendant of BUG-SUB-125 48fc0bb. Both current Widget guide pointers already match SHA-256 5bcfd1a51452e2b738b3778153c85e50d6deb7e5db7af4f003865a5dda57f9ba.
- Six Build pointers still hold old ad26f97 while current Build.md is 9857d2. Unchanged formal_domains.py focused asset check rejects Build.md on 8268.
## Planned correction
- Apply exact reviewed BUG-SUB-123 six-pointer commit 320eb61 to an isolated 8268 descendant. Verify resulting diff from 8268 changes only six top-level Build behavior_sha256 values; compare against common 98c ancestor for exactly eight intended Build and Widget pointer changes. Preserve historical nested review digests, example/source/doc fields, 417 other rows and global candidate_sha. Run focused positive and stale-pointer negative controls plus guard suite. No formal or G7 promotion.
