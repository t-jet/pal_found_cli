Subject: Two-pointer candidate and focused checks
Created: 2026-12-12T21:34:34
Updated: 2026-12-12T21:34:34
---
## Candidate
- Isolated commit 48fc0bb2d988f7bc1cbd1519bcf999289b46e9b1, parent f1f212a1a22a3611e438ea1abc252e4452367ee9; register SHA-256 a5b71acd2f8884e250f190ba0a0d265b92ebf2f53e689e89e3d6cc632d55f8ea.
- Exactly two top-level behavior_sha256 values changed: DevModeSettingsV2.enable and set_widget_set_manifest now bind reviewed guide SHA-256 c4f9e429715d1631160ef37817427ad579af7aeb4e4b93705fb792759eac0e81. Other 423 rows, both examples, nested historical semantic_review_evidence, source/doc hashes and global candidate_sha match parent. CRLF preserved; diff --check passes.
## Verification
- Negative control at f1f: unchanged formal_domains.py verify_candidate_assets exits 1 with Changed candidate asset: DevModeSettingsV2.md. Positive check at 48fc: same function verifies three Git assets, guide plus two examples. Workspace .venv guard suite: 59 passed.
- OWASP review: data-only digest correction; no executable, authentication, network, secret, parser or access-control behavior changed. Independent source/diff and QA readback remain. Full formal acceptance and G7 stay pending.
