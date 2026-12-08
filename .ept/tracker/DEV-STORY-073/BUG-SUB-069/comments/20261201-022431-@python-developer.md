Subject: Developer resolution evidence and time
Created: 2026-12-01T02:24:31
Updated: 2026-12-01T02:24:31
---
## Resolution evidence, 2026-12-01
- Preserved original reader v1 SHA 8df00e3a and failed run-443/run-444 trace hashes from the ticket. Both original traces have one POST, surfaced SDK ConnectionError or ReadTimeout, and no readback.
- Corrected reader v4 is 15,601 bytes, SHA-256 10899cfb2ea526eb162c142ea598d9006a63d7254eb55f0cc9bb8f4dee758186. Independent Tech Lead exact-byte static approval is BUG-SUB-069 comment 20261201-020959. V3 to v4 diff changes only two imports to public foundry_sdk classes; existing recovery path catches exact SDK types, attempts one Website.get after Website.deploy fault, returns uncertain on version mismatch, and has no write replay.
- QA targeted traces targeted-0 and targeted-1 rehashed to d92fcc5e and 1eea2e76. Each is OBSERVED with two ordered POST/GET requests, readback HTTP 200, zero deploy replay, uncertain decision, response/client closure, no boundary violation and no deadline. QA evidence is BUG-SUB-069 comment 20261201-021111.
- TESTEXEC-067 comment 20261201-022025 records uniform v4 regression: 868 exact traces, all OBSERVED; aggregate PASS with 423 operation and 445 annex keys, no missing, extra or findings. Rehashed aggregate df733e2d and technical results 7c72d9fd. This is synthetic current-host technical evidence only. Independent semantic score, final reviewer acceptance and live tenant effects remain unclaimed.
- Recorded 0.0144 hours for my directly measured workflow and verification interval 2026-12-01 00:23:20 to 00:24:12 UTC, 52 seconds. Historical v4 author coding time is unknown and excluded. Required Contains and Blocks links are registered; remove outbound Blocks only in Resolved per that status instruction. No unresolved QUESTION.
