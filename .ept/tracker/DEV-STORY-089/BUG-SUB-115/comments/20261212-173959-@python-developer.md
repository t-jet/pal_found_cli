Subject: Source-only OP04 worker protocol candidate
Created: 2026-12-12T17:39:59
Updated: 2026-12-12T17:39:59
---
## Developer candidate, held before execution (2026-12-12)

Exclusive path: .ept/tmp/rest089_safe_worker_v1. SHA-256: protocol.py ab039b6aaacff7a5d02d6345abd10211b0680b67a1a80a0ddaaff0c720bcbd95; public_worker.py 1e8691cc4a881abe01eddcfabbeed8f74b7c90071ad51d2bb78889a5d964e292; coordinator.py 65eaf5f1f6c9a58b3e67a7b6628e10f8db84dc5d3c7d0d28c8884c900c093600; test_protocol.py f67dde3fce77614fadca81009a70573bb515036b70eb3ea0394e1bda0f8207b5.

Source-only shape: public_worker loads a SHA-bound reader.py from its public mount, passes two fictional RIDs to run(client, requested_ids), uses pinned SDK 1.101.0 and HTTPX fake transport, and emits one request plus reader-output frames. Private coordinator Session sees exact request frame/body bytes and asks its injected private fixture callback for one response. It records request/response hashes and labels returned value as worker output. Protocol rejects duplicate JSON fields, nonfinite values, malformed/oversize frames, wrong call identity, surplus request/output, missing EOF, nonzero exit and absent cleanup indication.

Verification: six pure in-memory tests PASS; .venv Ruff PASS with --no-respect-gitignore. No worker, reader Python, WSL launcher, fake SDK call, denial control, or private oracle was executed or accessed. OWASP self-review: private expected data must stay outside public mount/process; cap frame and total bytes, call count and time in reviewed supervisor; prohibit filesystem/network/child egress via OS isolation, not Python monkeypatch; pin reader and launcher bytes; do not treat worker output or callback count as trusted SDK proof. Current candidate has no reviewed launcher, timeout implementation, stderr capture, SDK-path pin, independent cleanup receipt or same-policy denial evidence. It is not safe for reader execution yet.

Request independent Architect/Tech Lead static review of exact candidate and successor launch policy. Keep BUG115 In Progress, LINK-02569 and formal TESTEXEC083 hold. QA owns any later frozen reader code, fixed control run and score.
