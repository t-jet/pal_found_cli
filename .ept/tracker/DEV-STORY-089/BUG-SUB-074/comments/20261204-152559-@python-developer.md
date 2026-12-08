Subject: Dec 4 A07 comparator replay
Created: 2026-12-04T15:25:59
Updated: 2026-12-04T15:25:59
---
## Correction and evidence
Isolated comparator .ept/tmp/rest089_host_dec4/full_runner_v3.py SHA-256 8053a934b3e7406d1496b9c5586b71f4567f57504c3712a7677356ec5a9570c4 accepts public semantic labels repo_tests and DNS, and exact equivalents repository_tests and dns. It rejects unknown or duplicate surfaces, false denied values, absent/mismatched guard events, nonexistent private targets, wrong target hashes and fabricated event types. guard_controls.py passed two positives and eight negative mutations. Frozen v6 A07 replay SHA-256 b99ac96ad09e9de98adae83178ade874a821797fda6d1d08a2be1749db284db2 passed semantic and host-event validators. Original v5 false-denial report remains rejected.

Independent Tech Lead exact-byte review and QA formal retest pending. No acceptance claimed.
