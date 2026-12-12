Subject: OP04 public reader signature correction
Created: 2026-12-12T17:41:15
Updated: 2026-12-12T17:41:15
---
## Superseding source-only worker hash (2026-12-12)

QA supplied only the frozen public reader code path and SHA-256 32a1cff1e32fbda61aeacffec86a107e17579ee97cc59c57212798465cc67444, not its private oracle. Static inspection shows inspect_configs(client, connection_rids) on a configured FoundryClient, returning a tuple with typed SDK values. I corrected public_worker.py to use that exact signature and client route and normalize typed values without repr. New public_worker.py SHA-256 8bc5c4b5b86b3a17fb3ab80877d796003dda8b99848035e0934cd560e3e2e699 supersedes 1e8691cc in comment 173959. Other three source hashes unchanged. Six in-memory tests and Ruff PASS. This is static compatibility only; no reader code, worker, SDK fixture or launcher was executed. Independent source/host review and same-policy ordinary controls remain required.
