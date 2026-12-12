Subject: Targeted candidate asset check passed
Created: 2026-12-12T20:26:37
Updated: 2026-12-12T20:26:37
---
## Focused adapter check
At exact commit 320eb61fcbd897ca3be3e33490082911b3c2a039, invoked unchanged formal_domains.py verify_candidate_assets on the six Build register rows. It passed and verified seven unique Git assets: current Build.md plus six examples. This isolates the pointer repair. Full v1 adapter still fails separate historical REST075 case provenance comparison because frozen accepted case bytes retain the old behavior digest. DEV-065 verifier owner is reconciling historical and current bindings; no acceptance promotion.
