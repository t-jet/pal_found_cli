Subject: V19 guarded host checkpoint
Created: 2026-12-11T18:49:07
Updated: 2026-12-11T18:49:07
---
## V19 guarded host checkpoint (2026-12-11)
- Root cause: V18 host executes one fixed response and one SDK invoke; 15 QA-selected native cases need ordered follow-up observation.
- New versioned QA-only host: .ept/tmp/rest089_host_v19_sequence_candidate/native_reader_host_v19.py, SHA-256 ef9f5473f20595b4b35e3b1ea2739796288acf1d2fb32b1ba62d29586766d92f. Reader guard and binding copied byte-for-byte; frozen v13-v18 artifacts untouched.
- Host consumes public ordered sequence, enforces call budget and exact queue exhaustion, logs request/result/error/closure and guard denials. SDK 1.101.0 synthetic transport only. OP01 two-step POST/GET probe PASS; OP04 single-step positive PASS. Seven adverse controls rejected bad path/hash/budget/duplicate IDs or denied outbound DNS/socket/HTTP. Control script SHA-256 6cb3b1e24197c69a43398388c08f9689c6198f527f9df.
- QA owns 15-case 39-step fixture candidate SHA-256 59c4097e696f70ffaeca0524d3d0fa3179414baa26ed1ace4cd6b5e0a6724506 and independent probe. Host frozen at above hash for QA. Probe permits missing expected wire path/body hash only to discover SDK serialization; reader mode requires exact expected hashes.
- OWASP self-review: outbound DNS/socket/HTTP and child activity denied; input route constrained to public v2 namespace, bounded calls, no credentials or tenant network, structured trace only. No blind reader dispatch, semantic verdict, formal acceptance or ticket closure claimed. Q225 non-A01 procedure and trusted activity provider remain required.
