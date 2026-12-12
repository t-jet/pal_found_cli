Subject: Purpose v2 verifier guard coverage
Created: 2026-12-12T20:27:31
Updated: 2026-12-12T20:27:31
---
## Scoped tests
- Commit 053edd4ab69e4728e0832269129dcaaa35a04891 changes only formal_domains.py and test_offline_rest_acceptance_guards.py. Frozen v1 positive and negative checks still pass.
- New v2 positive controls cover NONE and PROCESS host claims. Negative controls reject wrong scorer, missing synthetic network denial, live substitute, failed dimension or score, false outer-reader denial, packet-task mismatch, wrong approval digest, tampered or absent score, changed skill tree, missing host cleanup and incomplete Purpose ID set.
- Workspace .venv: 74 passed in 99.17 seconds. Ruff, py_compile and git diff --check exit 0. No external connections or tenant calls. This scoped suite does not establish full project coverage threshold or 425-operation QA.
- UNITTEST-064 remains In Progress pending broader DEV-065 acceptance, historical REST075 provenance split and independent code review.
