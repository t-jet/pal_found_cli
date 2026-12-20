Subject: Frozen candidate and self-review
Created: 2026-12-20T12:16:17
Updated: 2026-12-20T12:16:17
---
## Candidate
Commit 0c0df96994f046d48d85c0ee8845de6a97956692, parent 6bb3a884, isolated .ept/tmp/dev095, clean. Added only .agents/skills/pal-found-dev/references/pipelines/advanced-python-transforms.md (SHA-256 0909C4DB42F03625744F75D4DFE06D5EA98FD9FEBD1AE05FCD0B66EF81DCE956), spark-output-metadata.md (01FC9712B685E4E93AD9E43A58C015F69A8A65F8A30141193CF776039FBB6560) and tests/test_feature015_advanced_workflows.py (023138747BBF8A0C15B3D87BD36223292B6AD7D758BD2B4D7E5F8C5580913203). Shared navigation unchanged.

## Verification
Synthetic examples 7/7 PASS; focused documentation/hygiene plus synthetic 25/25 PASS; CRLF-aware staged diff check PASS. Broader documented_examples check failed because local Python lacks dotenv; no changed path in that failure. Independent Architect CODEREVIEW-089 and QA TESTCASE-088 requested.

## Security and scope
OWASP review: examples use declared resource paths and prepared dependencies; no credentials, network calls, or tenant mutations in fixture. Container example invokes a fixed approved executable with argv and check=True, no shell interpolation. File example bounds read size, names malformed path and stops on empty input. GPU/image publication and Foundry build remain unobserved.
