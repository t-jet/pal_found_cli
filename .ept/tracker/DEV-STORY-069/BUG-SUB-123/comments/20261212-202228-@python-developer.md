Subject: Developer reproduction and six-row fix plan
Created: 2026-12-12T20:22:28
Updated: 2026-12-12T20:22:28
---
## Reproduction and root cause
- Clean isolated skills worktree at 98c8bc6289009b0353753af6f8a8ebe33f36765c; SDK target 1.101.0. Current Build.md SHA-256 9857d2e15003fa3fed512b64a382ad9b5c3fc265eb2de466500ad441e916fcd4. Six Build behavior rows still hold ad26f97daf4f9b9a117c28f343794e5eb710e0967d85072976985d4541b64499.
- Reproduced formal_domains.py with exact revision: eight historical partitions verify 261 IDs, then exit 1 with Changed candidate asset: Build.md. The reviewed 81ce to 98c guide diff adds one Build.create recovery clarification; register pointers were not rebound.
## Fix plan
- Change only six Build behavior_sha256 values to the current guide SHA. Preserve all remaining rows, verdicts, example/source/doc hashes, and global candidate_sha.
- Verify exact six-field diff, current Git guide hash, focused formal asset check and independent source/QA review. No formal 425 or G7 promotion.
