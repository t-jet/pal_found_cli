Subject: Root cause and scoped correction plan
Created: 2026-11-30T19:38:09
Updated: 2026-11-30T19:38:09
---
## Reproduction and root cause
At clean skills candidate 06a1303, the ComputeSeconds model page SHA-256 06547094501366322d25aad1c87a323609f6d702918c754e443507790ad61ecb states that compute-seconds measure consumed compute time. The renderer note in scripts/offline_rest_catalog.py carries the same sentence. Frozen SDK 1.101.0 defines ComputeSeconds only as a float alias. Palantir Resource Management usage types snapshot SHA-256 c1a9fd69f4358cb525611b643e7f15759e23043d713816af237bbdfec843f147 says compute-second is a unit of computational work and not elapsed time. This is a static prose defect; no runtime application log or tenant call exists.
## Fix plan
Change only the authored renderer meaning sentence and its generated page in an isolated successor. Keep SDK alias, license, links and other reviewed text intact. Verify source-backed wording, generated page hash, affected consumer references and focused renderer/catalog tests. Record changed files and OWASP review, then request independent Tech Lead review and QA retest. No formal acceptance transfer.
