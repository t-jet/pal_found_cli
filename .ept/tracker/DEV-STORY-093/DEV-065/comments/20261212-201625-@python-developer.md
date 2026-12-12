Subject: Build guide register drift exact readback
Created: 2026-12-12T20:16:25
Updated: 2026-12-12T20:16:25
---
## 2026-12-12 candidate asset readback
- Candidate 98c8bc6289009b0353753af6f8a8ebe33f36765c is clean. Build.md SHA-256 is 9857d2e15003fa3fed512b64a382ad9b5c3fc265eb2de466500ad441e916fcd4; register stores ad26f97daf4f9b9a117c28f343794e5eb710e0967d85072976985d4541b64499.
- Six accepted register rows share this behavior page: Build.cancel, Build.create, Build.get, Build.get_batch, Build.jobs, Build.search. Each example hash still matches its current blob. The Build.create contract remains SHA-256 96fd11e0d67af9bde3db0119015b6170fabab2633f4385fc3b15fe9a9e635dd9. Git diff 81ce8de to 98c8bc6 changes only Build.md and URL audit.
- Existing formal_domains.py at 98c8bc6 verified eight historical partitions and 261 IDs, then exited 1 at verify_candidate_assets with Changed candidate asset: Build.md. Historical formal report and review hashes remain frozen. Current six-row register rebind needs a DEV-STORY-069 QA defect owner and independent source/QA review; DEV-065 ticket scope permits tests and fixtures only. No register edit, verdict promotion, or 425 claim.
