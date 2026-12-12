Subject: Developer reproduction and two-pointer plan
Created: 2026-12-12T21:32:57
Updated: 2026-12-12T21:32:57
---
## Reproduction and root cause
- Clean isolated skills worktree at f1f212a1a22a3611e438ea1abc252e4452367ee9; SDK target 1.101.0. Corrected DevModeSettingsV2.md SHA-256 c4f9e429715d1631160ef37817427ad579af7aeb4e4b93705fb792759eac0e81. Both top-level register behavior_sha256 values remain aea38b9e4dcdefbd4245cc907579e99c4da246370645d25fe8de397f4a9d3c46. Both example hashes match current bytes.
- Unchanged formal_domains.py verify_candidate_assets on the two rows exits 1 with Changed candidate asset: DevModeSettingsV2.md. The f1f guide diff adds reviewed Vite authorization discovery detail; register pointers were not rebound. Nested semantic_review_evidence behavior hashes record historical review and must remain frozen.
## Fix plan
- Update only top-level behavior_sha256 for enable and set_widget_set_manifest to the corrected guide hash. Preserve nested historical evidence, other 423 rows, examples, source/doc hashes and global candidate_sha.
- Verify exact two-field diff, negative stale-pointer control, focused positive asset check, existing guard tests and independent QA/source review. No formal operation or G7 promotion.
