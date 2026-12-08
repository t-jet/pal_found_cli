Subject: Candidate fix and regression evidence
Created: 2026-12-01T02:32:16
Updated: 2026-12-01T02:32:16
---
## 2026-12-01 developer fix and review request

Root cause: native host constructed ConnectionClient (or peer resource client) and passed it as invoke(client, ...), while public guide and frozen helper use root FoundryClient namespaces. The async root constructor also requires preview=True; a first synthetic probe caught this before any request.

Candidate .ept/tmp/rest089_host070_071_candidate/ now supplies FoundryClient and AsyncFoundryClient through the existing MockTransport. It retains the BUG-SUB-068 helper hash and write guard. Flow SHA-256 982787933f9d60d53215e85fdb4c6f5e30f56ce9511a4401892ecdafd759c16; native host SHA-256 3775d9cceee486ce41309279977772e981fa61ca1968ca430a61852e696db9a.

Synthetic sync and async root calls each produced exactly one POST to the connection route; native helper, wrong SHA, helper write, private read and network negatives passed. Original first collect SHA-256 2bf10959f33c6ef2a308600c2c74c3bedfdc5310f48bfc745753960470a15990 remains 49 cases/557 FAIL probes. Frozen 90-file reader metadata SHA-256 7349f76fbfe61935c348e5c7d53249ad69c7c1ab822cdc355c7fd51664723fc6 and each inventoried file hash remain unchanged. Candidate preflight and revision 7 check exit 0. No formal collect or remote call.

OWASP Top 10 self-review: synthetic token only; MockTransport receives the request; public network, private file, child process and write guards remain active. Process audit is cooperative, not an OS sandbox. Independent Tech Lead review and QA retest remain pending.
