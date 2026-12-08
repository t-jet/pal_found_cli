Subject: Open-stage reproduction and design route
Created: 2026-11-30T20:24:55
Updated: 2026-11-30T20:24:55
---
## Reproduction and route
- Windows PowerShell, released CLI ef3c6cc and pinned SDK 1.101.0. QA offline probe `repro_select_v2.py` shows all three object-set load commands reject `--select-v2` without `--select` before transport. Expected: exclusive selectV2 body, with no select key; actual: CLI parser requires select. No tenant request made.
- Read indexed SA-DES-014 REST/source fidelity design and QUESTION-221 Architect decision 20261130-201715. Decision approves one confined authenticated RequestInfo adapter for selectV2-only and native SDK for select-only, with exact paths, preview and typed responses. QUESTION-221 Closed.
- Implement and test in isolated CLI worktree, preserving other changes.
