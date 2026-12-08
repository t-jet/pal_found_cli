Subject: Developer fix verification and Resolved gate
Created: 2026-12-01T02:54:07
Updated: 2026-12-01T02:54:07
---
## Root cause and correction
- Frozen v4 repeated sample_element for length-1000 bodies. Its index 1 differs from each exact public ordered list; three guarded requests reached transport and returned SDKInternalError. Tech Lead classified reader construction, not fixture or host comparison, in 20261201-023538.
- Versioned v5 SHA-256 d5167a2203620e1fe91de0f23f711a09a9bad74178dcff843a302d814eb342f1 constructs the three valid 1,000-entry RID/path lists. Tech Lead exact-byte review 20261201-024039 approved this scoped change and unchanged zero, 1001 and omitted-body paths. I rehashed the local v5 file to the same SHA.
## Regression evidence
- I rehashed the three targeted v5 trace files to fb932bd6, 2ec56703 and b2e4bb44 prefixes recorded by QA. Each shows OBSERVED, one request, one response, closed response/client, no boundary violation or deadline overrun. QA 20261201-024154 records exact decoded wire-body equality and HTTP 200 for R073-O06, O22 and O24.
- I rehashed v5 aggregate to ea6d2107e29899ac7fb9107774ecb8271287196b111a99c0757028928ebd277c. Parsed status PASS, 868 expected and observed keys, zero missing/extra/findings. TESTEXEC-067 20261201-025116 records 423 operation and 445 annex runs under one reviewed v5 SHA. This is technical regression evidence only. Independent full trace review and fresh semantic score remain QA work.
- Links: parent Contains LINK-02310; this bug Blocks TESTEXEC-067 via LINK-02311. Measured only my workflow verification from 2026-12-01 00:52:58 through 00:53:34 UTC: 0.01 hour in frontmatter. Earlier reader authoring time was not supplied and is excluded. No code or remote target was changed in this handoff. No new credential, authorization, transport or logging path was introduced by the scoped v5 change per Tech Lead byte review.
